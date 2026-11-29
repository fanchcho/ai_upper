"""Fractional CSS table rows in the selectable QML document.

The portable renderer keeps QTextTable. The QML copy uses fixed-height text
blocks and tab columns so Qt's integer cell allocator cannot round each row.
"""
import math
from utils.qt_compat import QtCore, QtGui
from .document import CODE_LANGUAGE_PROPERTY, QUOTE_TABLE_PROPERTY

ROW_DATA = int(QtGui.QTextFormat.UserProperty) + 81


def prepare_table_rows(document, scale):
    tables = []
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
                # A tab row is valid for single-line max-content cells. Keep
                # QTextTable for wrapped/multiblock cells so its independent
                # column wrapping and selection remain available.
                if cell.firstCursorPosition().block() != cell.lastCursorPosition().block():
                    multiline = True
                cells.append((fragment, cell.firstCursorPosition().blockFormat(), cell.format().background()))
            rows.append(cells)
        if multiline or sum(widths) >= document.textWidth():
            continue
        following_format = QtGui.QTextBlockFormat(document.findBlock(table.lastPosition()+1).blockFormat())
        top = table.format().topMargin()
        bottom = table.format().bottomMargin()
        cursor = QtGui.QTextCursor(document)
        cursor.setPosition(table.firstPosition()-1)
        cursor.setPosition(table.lastPosition()+1, QtGui.QTextCursor.KeepAnchor)
        cursor.removeSelectedText()
        if cursor.positionInBlock():
            cursor.insertBlock(QtGui.QTextBlockFormat())
        row_height = math.floor((13 * 1.65 + 13) * scale * 64) / 64
        for row, cells in enumerate(rows):
            if row:
                cursor.insertBlock()
            fmt = QtGui.QTextBlockFormat()
            fmt.setLineHeight(row_height, QtGui.QTextBlockFormat.FixedHeight.value)
            fmt.setTopMargin(top + .5 * scale if row == 0 else 0)
            fmt.setBottomMargin(bottom + .5 * scale if row == len(rows)-1 else 0)
            fmt.setProperty(ROW_DATA, {'widths': widths, 'row': row, 'rows': len(rows), 'height': row_height, 'scale': scale, 'header': row == 0, 'background': cells[0][2].color().name(QtGui.QColor.HexArgb) if cells[0][2].style() != QtCore.Qt.NoBrush else ''})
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
            for fragment, _, _ in cells:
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
        cursor.insertBlock(following_format)


def attach_row_grids(quick_document, document, color):
    parent=quick_document.parent();grids=[];block=document.begin()
    while block.isValid():
        data=block.blockFormat().property(ROW_DATA)
        if data:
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
            rect.setHeight(data['height']*data['rows'])
            row_lines = [rect.y()+i*data['height'] for i in range(data['rows']+1)]
            col_lines = [rect.x()]
            for width in data['widths']:
                col_lines.append(col_lines[-1]+width)
            grid=TableGridOverlay(parent,rect,row_lines,col_lines,color)
            grid.setWidth(rect.width())
            grid._backgrounds=[]
            probe=block
            from .viewport import TableCellBackground
            for row in range(data['rows']):
                info=probe.blockFormat().property(ROW_DATA)
                if info and info['background']:
                    box=QtCore.QRectF(rect.x(),rect.y()+row*data['height'],sum(data['widths']),data['height'])
                    background=TableCellBackground(parent,box,QtGui.QColor(info['background']))
                    background.setParent(grid);grid._backgrounds.append(background)
                probe=probe.next()
            grids.append(grid)
        block=block.next()
    return grids
