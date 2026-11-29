# 中文维护说明：实现 table_rows 对应的产品渲染或验证职责；边界见下方模块说明。
"""Fractional CSS table rows in the selectable QML document.

The portable renderer keeps QTextTable. The QML copy uses fixed-height text
blocks and tab columns so Qt's integer cell allocator cannot round each row.
"""
import math
from utils.qt_compat import QtCore, QtGui, QtQuick
from .document import CODE_LANGUAGE_PROPERTY, QUOTE_TABLE_PROPERTY

ROW_DATA = int(QtGui.QTextFormat.UserProperty) + 81



def _cell_document(fragment, width, scale):
    doc = QtGui.QTextDocument()
    doc.setDocumentMargin(0)
    cursor = QtGui.QTextCursor(doc)
    cursor.insertFragment(fragment)
    cursor.setPosition(0)
    cursor.setPosition(min(4, doc.characterCount()-1), QtGui.QTextCursor.KeepAnchor)
    cursor.removeSelectedText()
    # Column max-content widths use design advances. Full horizontal hinting
    # can round a fitting word beyond that width (e.g. 23.6875 -> 24 px) and
    # add a spurious line. Keep cell shaping in the same design metric space.
    runs = []
    block = doc.begin()
    while block.isValid():
        iterator = block.begin()
        while not iterator.atEnd():
            fragment = iterator.fragment()
            if fragment.isValid():
                fmt = fragment.charFormat()
                font = fmt.font()
                font.setHintingPreference(QtGui.QFont.PreferNoHinting)
                fmt.setFont(font)
                runs.append((fragment.position(), fragment.length(), fmt))
            iterator += 1
        block = block.next()
    for start, length, fmt in runs:
        cursor.setPosition(start)
        cursor.setPosition(start + length, QtGui.QTextCursor.KeepAnchor)
        cursor.setCharFormat(fmt)
    block = doc.begin()
    while block.isValid():
        fmt = block.blockFormat()
        fmt.setLeftMargin(0); fmt.setRightMargin(0)
        fmt.setTopMargin(0); fmt.setBottomMargin(0)
        fmt.clearBackground()
        fmt.setLineHeight(math.floor(13*1.65*scale*64)/64,
                          QtGui.QTextBlockFormat.FixedHeight.value)
        QtGui.QTextCursor(block).setBlockFormat(fmt)
        block = block.next()
    from .inline import prepare_inline_boxes
    prepare_inline_boxes(doc)
    doc.setTextWidth(max(1, width-21*scale))
    # Qt's wrap-anywhere includes the last glyph's right ink bearing. CSS
    # wraps by advance, allowing ink to extend into padding. If every block's
    # advance fits, keep the unwrapped layout; never enlarge the column to
    # accommodate an overhanging glyph.
    wrapped = doc.defaultTextOption()
    unwrapped = QtGui.QTextOption(wrapped)
    unwrapped.setWrapMode(QtGui.QTextOption.NoWrap)
    doc.setDefaultTextOption(unwrapped)
    doc.documentLayout().documentSize()
    block = doc.begin()
    fits = True
    while block.isValid():
        for i in range(block.layout().lineCount()):
            fits = fits and block.layout().lineAt(i).horizontalAdvance() <= doc.textWidth()
        block = block.next()
    if not fits:
        doc.setDefaultTextOption(wrapped)
    doc.documentLayout().documentSize()
    return doc


class _CellSurface(QtQuick.QQuickPaintedItem):
    def __init__(self, parent, document, style):
        super().__init__(parent)
        self.document = document
        # A compressed column can be narrower than one indivisible glyph.
        # Keep wrapping at the column width, but retain its complete ink in
        # the cell's padding. Integral backing extents avoid texture rescaling.
        from fractions import Fraction
        alignment = Fraction(self.window().devicePixelRatio()).limit_denominator(64).denominator
        right = document.textWidth()
        block = document.begin()
        while block.isValid():
            for i in range(block.layout().lineCount()):
                right = max(right, block.layout().lineAt(i).naturalTextRect().right())
            block = block.next()
        self.setWidth(math.ceil(right/alignment)*alignment)
        self.setHeight(math.ceil(document.size().height()/alignment)*alignment)
        self.setAcceptedMouseButtons(QtCore.Qt.NoButton)
        from .inline import attach_inline_boxes, browser_font_metrics
        block = document.begin()
        while block.isValid():
            font = QtGui.QFont(block.charFormat().font())
            font.setPixelSize(round(13*style.scale))
            ascent, descent, _ = browser_font_metrics(font, self.window().devicePixelRatio())
            baseline = math.floor((13*style.scale*1.65-ascent-descent)/2)+ascent
            for i in range(block.layout().lineCount()):
                line = block.layout().lineAt(i)
                line.setPosition(QtCore.QPointF(line.x(), i*block.blockFormat().lineHeight()+baseline-line.ascent()))
            block = block.next()
        class Owner:
            def parent(adapter):
                return self
        self._inline_boxes = attach_inline_boxes(Owner(), document, style)

    def paint(self, painter):
        self.document.drawContents(painter)


class _CellContents(QtQuick.QQuickItem):
    def __init__(self, parent, rect, documents, widths, heights, style):
        super().__init__(parent)
        self.setPosition(rect.topLeft()); self.setSize(rect.size())
        self.setAcceptedMouseButtons(QtCore.Qt.NoButton)
        self.documents = documents
        y = 0.0
        for row, height in zip(documents, heights):
            x = 0.0
            for doc, width in zip(row, widths):
                cell = _CellSurface(self, doc, style)
                # UA table-cell vertical-align:middle distributes the free
                # row space equally, including padding and collapsed borders.
                cell.setPosition(QtCore.QPointF(x+11*style.scale,
                                               y+(height-doc.size().height())/2))
                x += width
            y += height

def prepare_table_rows(document, scale):
    tables = []
    document._fractional_cells = []
    def visit(frame):
        for child in frame.childFrames():
            if isinstance(child, QtGui.QTextTable):
                if (not child.format().boolProperty(QUOTE_TABLE_PROPERTY)
                        and not child.cellAt(child.rows()-1, 0).firstCursorPosition().block().blockFormat().hasProperty(CODE_LANGUAGE_PROPERTY)):
                    tables.append(child)
            visit(child)
    visit(document.rootFrame())
    for table in reversed(tables):
        widths = [c.rawValue() for c in table.format().columnWidthConstraints()]
        if len(widths) != table.columns():
            continue
        rows = []
        multiline = False
        for row in range(table.rows()):
            cells = []
            for col in range(table.columns()):
                cell = table.cellAt(row, col)
                cursor = cell.firstCursorPosition()
                cursor.setPosition(cell.lastCursorPosition().position(), QtGui.QTextCursor.KeepAnchor)
                fragment = QtGui.QTextDocumentFragment(cursor)
                # Wrapped/multiblock cells use independent documents; a single
                # tab row cannot wrap each column independently.
                if cell.firstCursorPosition().block() != cell.lastCursorPosition().block():
                    multiline = True
                cells.append((fragment, cell.firstCursorPosition().blockFormat(), cell.format().background()))
            rows.append(cells)
        if document.textWidth() <= 0:
            continue
        independent = multiline or sum(widths) >= document.textWidth()
        documents = [[_cell_document(cell[0], width, scale)
                      for cell, width in zip(row, widths)] for row in rows]
        # Collapsed outer half-borders can leave one pixel between the summed
        # columns and the viewport. Use actual cell wrapping, not that spare
        # pixel, to decide whether a tab row can represent the table.
        for row in documents:
            for doc in row:
                block = doc.begin()
                while block.isValid():
                    independent = independent or block.layout().lineCount() > 1
                    block = block.next()
        heights = [max(doc.size().height() for doc in row) + 13*scale
                   for row in documents] if independent else [
                       math.floor((13*1.65+13)*scale*64)/64] * len(rows)
        cell_index = len(document._fractional_cells)
        document._fractional_cells.append(documents)
        following_format = QtGui.QTextBlockFormat(document.findBlock(table.lastPosition()+1).blockFormat())
        top = table.format().topMargin()
        bottom = table.format().bottomMargin()
        cursor = QtGui.QTextCursor(document)
        cursor.setPosition(table.firstPosition()-1)
        cursor.setPosition(table.lastPosition()+1, QtGui.QTextCursor.KeepAnchor)
        cursor.removeSelectedText()
        if cursor.positionInBlock():
            cursor.insertBlock(QtGui.QTextBlockFormat())
        row_height = heights[0]
        for row, cells in enumerate(rows):
            if row:
                cursor.insertBlock()
            fmt = QtGui.QTextBlockFormat()
            row_height = heights[row]
            fmt.setLineHeight(row_height, QtGui.QTextBlockFormat.FixedHeight.value)
            fmt.setTopMargin(top + .5 * scale if row == 0 else 0)
            fmt.setBottomMargin(bottom + .5 * scale if row == len(rows)-1 else 0)
            fmt.setProperty(ROW_DATA, {'widths': widths, 'row': row, 'rows': len(rows), 'height': row_height, 'scale': scale, 'header': row == 0, 'independent': independent, 'heights': heights, 'cell_index': cell_index, 'texts': [doc.toPlainText() for doc in documents[row]], 'background': cells[0][2].color().name(QtGui.QColor.HexArgb) if cells[0][2].style() != QtCore.Qt.NoBrush else ''})
            tabs = []
            x = 0.0
            for col, width in enumerate(widths):
                alignment = cells[col][1].alignment()
                if alignment & QtCore.Qt.AlignRight:
                    pos, kind = x+width-10*scale, QtGui.QTextOption.RightTab
                elif alignment & QtCore.Qt.AlignHCenter:
                    pos, kind = x+width/2, QtGui.QTextOption.CenterTab
                else:
                    pos, kind = x+11*scale, QtGui.QTextOption.LeftTab
                tabs.append(QtGui.QTextOption.Tab(pos, kind))
                x += width
            fmt.setTabPositions(tabs)
            cursor.setBlockFormat(fmt)
            for col, (fragment, _, _) in enumerate(cells):
                if independent:
                    cursor.insertText('\t'+documents[row][col].toPlainText().replace('\n', ' ').replace('\u2028', ' '), QtGui.QTextCharFormat())
                    continue
                cursor.insertText('\t', QtGui.QTextCharFormat())
                start = cursor.position()
                cursor.insertFragment(fragment)
                end = cursor.position()
                # Drop the portable table's transparent row strut and NBSP pad.
                trim = QtGui.QTextCursor(document)
                trim.setPosition(start)
                trim.setPosition(min(start+4, end), QtGui.QTextCursor.KeepAnchor)
                trim.removeSelectedText()
                cursor.setPosition(end - min(4, end-start))
                cursor.setBlockFormat(fmt)
            if independent:
                # The actual cell documents wrap independently; this semantic
                # row reserves their exact fractional height in the main flow.
                block = cursor.block()
                hidden = QtGui.QTextCharFormat()
                hidden.setForeground(QtGui.QColor('transparent'))
                hidden.setFontPointSize(.1)
                cursor.setPosition(block.position())
                cursor.setPosition(block.position()+block.length()-1, QtGui.QTextCursor.KeepAnchor)
                cursor.mergeCharFormat(hidden)
                cursor.clearSelection()
        cursor.insertBlock(following_format)


def attach_row_grids(quick_document, document, color, style):
    parent=quick_document.parent();grids=[];block=document.begin()
    while block.isValid():
        data=block.blockFormat().property(ROW_DATA)
        if data and not data.get('independent'):
            line = block.layout().lineAt(0)
            font = QtGui.QFont(block.charFormat().font())
            scale = data['scale']
            font.setPixelSize(round(13 * scale))
            from .inline import browser_font_metrics
            window = parent.window()
            ascent, descent, _ = browser_font_metrics(font, window.devicePixelRatio() if window else 1)
            baseline = 6.5 * scale + math.floor((13 * scale * 1.65 - ascent - descent) / 2) + ascent
            line.setPosition(QtCore.QPointF(line.x(), baseline - line.ascent()))
        if data and data['row'] == 0:
            rect=document.documentLayout().blockBoundingRect(block)
            from .viewport import TableGridOverlay
            rect.setWidth(sum(data['widths']))
            rect.setHeight(sum(data['heights']))
            row_lines = [rect.y()]
            for height in data['heights']:
                row_lines.append(row_lines[-1]+height)
            col_lines = [rect.x()]
            for width in data['widths']:
                col_lines.append(col_lines[-1]+width)
            grid=TableGridOverlay(parent,rect,row_lines,col_lines,color)
            grid.setWidth(rect.width())
            grid._backgrounds=[]
            probe=block
            texts=[]; documents=[]; row_top=rect.y()
            from .viewport import TableCellBackground
            for row in range(data['rows']):
                info=probe.blockFormat().property(ROW_DATA)
                texts.append(info['texts'])
                if data['independent']:
                    documents.append(document._fractional_cells[data['cell_index']][row])
                if info and info['background']:
                    box=QtCore.QRectF(rect.x(),row_top,sum(data['widths']),data['heights'][row])
                    background=TableCellBackground(parent,box,QtGui.QColor(info['background']))
                    background.setParent(grid);grid._backgrounds.append(background)
                row_top += data['heights'][row]
                probe=probe.next()
            if data['independent']:
                contents=_CellContents(parent,rect,documents,data['widths'],data['heights'],style)
                contents.setParent(grid);grid._backgrounds.append(contents)
            from .table_selection import TableSelection
            grid._selection=TableSelection(parent,rect,data['widths'],data['heights'],texts,
                                           documents if data['independent'] else None, data['scale'])
            grid._selection.setParent(grid)
            grids.append(grid)
        block=block.next()
    return grids
