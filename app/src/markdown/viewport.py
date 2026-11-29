# 中文维护说明：模块职责 — Local viewports for overflowing code in the shared QML text document.
"""Local viewports for overflowing code in the shared QML text document."""
import math
from utils.qt_compat import QtCore, QtGui, QtQuick
from .document import CODE_LANGUAGE_PROPERTY, QUOTE_TABLE_PROPERTY


class CodeViewport(QtQuick.QQuickPaintedItem):
    contentXChanged = QtCore.Signal()

    def __init__(self, parent, document, rect, width, background):
        super().__init__(parent)
        self.setObjectName("codeViewport")
        self.document = document
        self.rect = rect
        self._content_x = 0.0
        self.content_width = rect.width()
        self.background = background
        self.setX(rect.x())
        self.setY(rect.y())
        self.setWidth(width)
        self.setHeight(rect.height())
        self.setZ(1)
        self.setAcceptedMouseButtons(QtCore.Qt.NoButton)

    @QtCore.Property(float, notify=contentXChanged)
    def contentX(self):
        return self._content_x

    @QtCore.Property(float, constant=True)
    def contentWidth(self):
        return self.content_width

    def wheelEvent(self, event):
        # Vertical wheel events retain the enclosing Flickable's behavior.
        horizontal = event.pixelDelta().x() or event.angleDelta().x()
        if not horizontal and event.modifiers() & QtCore.Qt.ShiftModifier:
            horizontal = event.pixelDelta().y() or event.angleDelta().y()
        if not horizontal:
            event.ignore()
            return
        self._content_x = max(0.0, min(self.content_width - self.width(),
                                     self._content_x - horizontal))
        self.contentXChanged.emit()
        self.update()
        event.accept()

    def paint(self, painter):
        painter.fillRect(self.boundingRect(), self.background)
        painter.setClipRect(self.boundingRect())
        painter.translate(-self.rect.x() - self._content_x, -self.rect.y())
        self.document.drawContents(painter, QtCore.QRectF(
            self.rect.x() + self._content_x, self.rect.y(), self.width(), self.height()))


def attach_code_viewports(quick_document, document, background):
    parent = quick_document.parent()
    if not isinstance(parent, QtQuick.QQuickItem):
        return []
    overlays = []
    layout = document.documentLayout()
    width = parent.width()

    def visit(frame):
        for child in frame.childFrames():
            if isinstance(child, QtGui.QTextTable) and child.columns() == 1:
                cell = child.cellAt(child.rows() - 1, 0)
                block = cell.firstCursorPosition().block()
                if block.blockFormat().hasProperty(CODE_LANGUAGE_PROPERTY):
                    rect = layout.frameBoundingRect(child)
                    if rect.width() > width + 2:
                        # Keep the language header fixed; scroll code content only.
                        if child.rows() > 1:
                            rect.setTop(layout.blockBoundingRect(block).top())
                        overlays.append(CodeViewport(parent, document, rect,
                                                     width - rect.x(), background))
            visit(child)
    visit(document.rootFrame())
    return overlays


class _GridSurface(QtQuick.QQuickPaintedItem):
    def __init__(self, owner):
        super().__init__(owner)
        self.owner = owner
        self.setAcceptedMouseButtons(QtCore.Qt.NoButton)

    def paint(self, painter):
        self.owner.paint(painter)


class TableGridOverlay(QtQuick.QQuickItem):
    """Collapsed CSS borders over native, selectable table text.

    Logical row boundaries retain the document's fractional fixed heights.
    The 1px border's leading edge is rounded in CSS space, while the backing
    texture has an integral physical extent to avoid stretching its pixels.
    """

    def __init__(self, parent, rect, row_lines, col_lines, color):
        super().__init__(parent)
        self.setObjectName("tableGrid")
        self._rect = rect
        self._row_lines = list(row_lines)
        self._col_lines = list(col_lines)
        self._color = color
        # Integer origin: the table frame itself lands on x.5; drawing from a
        # rounded origin keeps every line on whole pixels.
        self.setX(round(rect.x()))
        self.setY(math.floor(rect.y()))
        self.setWidth(max(1, round(rect.width())))
        self.setHeight(max(1, math.floor(row_lines[-1]) - math.floor(row_lines[0]) + 1))
        self.setZ(0.5)
        self.setAcceptedMouseButtons(QtCore.Qt.NoButton)
        self._surface = _GridSurface(self)
        self.widthChanged.connect(self._resize_surface)
        self.heightChanged.connect(self._resize_surface)
        self._resize_surface()
        if self.window():
            self.window().afterAnimating.connect(self._align_surface)
            self._align_surface()

    def _resize_surface(self):
        self._surface.update()

    def paint(self, painter):
        from .grid_raster import grid_image
        window = self.window()
        scale = window.devicePixelRatio() if window else 1.0
        scene = self.mapToScene(QtCore.QPointF())
        ancestor = self.parentItem()
        layer = QtCore.QPointF()
        while ancestor is not None:
            if ancestor.inherits('QQuickFlickable'):
                # Chromium 130 ComputeLCDTextPreference: low-density LCD
                # text stays in the root layer; high density allows scrolling
                # content to own a raster layer. This selects a layer, never
                # a border coordinate or an empirically fitted pixel offset.
                if scale >= 1.5:
                    layer = ancestor.mapToScene(QtCore.QPointF())
                break
            ancestor = ancestor.parentItem()
        origin = self.parentItem().mapToScene(QtCore.QPointF())
        key = (origin.x(), origin.y(), layer.x(), layer.y(), scale,
               tuple(self._row_lines), tuple(self._col_lines), self.x(), self.y(),
               self.width(), self.height(), self._color.rgba())
        if key != getattr(self, '_raster_key', None):
            self._raster = grid_image(origin, layer, scale, self._row_lines,
                                      self._col_lines, self.x(), self.y(),
                                      self.width(), self.height(), self._color)
            self._raster_key = key
        image, bounds = self._raster
        painter.drawImage(QtCore.QPointF(bounds.x()/scale-scene.x()-self._surface.x(),
                                        bounds.y()/scale-scene.y()-self._surface.y()), image)

    def _align_surface(self):
        window = self.window()
        if not window:
            return
        scale = window.devicePixelRatio()
        scene = self.mapToScene(QtCore.QPointF())
        x = math.floor(scene.x()*scale)-2
        y = math.floor(scene.y()*scale)-2
        self._surface.setX(x/scale-scene.x())
        self._surface.setY(y/scale-scene.y())
        self._surface.setWidth((math.ceil((scene.x()+self.width())*scale)-x+2)/scale)
        self._surface.setHeight((math.ceil((scene.y()+self.height())*scale)-y+2)/scale)
        key = (scale, scene.x(), scene.y(), self.width(), self.height())
        if key != getattr(self, "_surface_key", None):
            self._surface_key = key
            self._surface.update()


class TableCellBackground(QtQuick.QQuickPaintedItem):
    """Paint cell backgrounds below inline boxes and native selectable glyphs."""

    def __init__(self, parent, rect, color):
        super().__init__(parent)
        self.setObjectName("tableCellBackground")
        self.setX(rect.x()); self.setY(rect.y())
        self.setWidth(rect.width()); self.setHeight(rect.height())
        self.setZ(-1)
        self.color = color
        self.setAcceptedMouseButtons(QtCore.Qt.NoButton)

    def paint(self, painter):
        painter.fillRect(self.boundingRect(), self.color)


def _iter_tables(frame):
    for child in frame.childFrames():
        if isinstance(child, QtGui.QTextTable):
            yield child
        yield from _iter_tables(child)


def _is_code_table(table):
    """Code blocks are single-column tables whose last cell carries the language."""
    if table.columns() != 1:
        return False
    block = table.cellAt(table.rows() - 1, 0).firstCursorPosition().block()
    return block.blockFormat().hasProperty(CODE_LANGUAGE_PROPERTY)


def attach_table_grids(quick_document, document, color, cell_padding=10.0):
    """Strip the QML copy's table frame border and paint a pixel-exact grid.

    Only the *attached* copy is touched: the renderer's own document keeps its
    ``QTextTableFormat`` border for non-QML consumers (tests / drawContents).

    Geometry comes from cell block rects, not ``frameBoundingRect``: the latter
    includes the table tail block (measured 156px for a 4Ã—35px table), while
    the rendered grid is exactly ``row_height * rows`` tall.
    """
    parent = quick_document.parent()
    if not isinstance(parent, QtQuick.QQuickItem):
        return []
    layout = document.documentLayout()
    overlays = []
    for table in _iter_tables(document.rootFrame()):
        if _is_code_table(table) or table.format().boolProperty(QUOTE_TABLE_PROPERTY):
            continue
        rows = table.rows()
        columns = table.columns()
        if rows <= 0 or columns <= 0:
            continue
        # The renderer's fixed row box already contains the CSS 1px border.
        # QML paints that border below, so retaining Qt cell borders would
        # count it again and add a 2.5px outer inset. Remove them BEFORE
        # measuring, otherwise the overlay keeps obsolete frame geometry.
        stripped = QtGui.QTextTableFormat(table.format())
        stripped.setBorder(0.0)
        table.setFormat(stripped)
        for row in range(rows):
            for column in range(columns):
                cell = table.cellAt(row, column)
                fmt = cell.format().toTableCellFormat()
                fmt.setBorder(0.0)
                for setter in (fmt.setLeftBorder, fmt.setRightBorder,
                               fmt.setTopBorder, fmt.setBottomBorder):
                    setter(0.0)
                cell.setFormat(fmt)
                # The portable document uses three transparent NBSPs. Their
                # font-dependent width is not CSS padding: reserve 10px plus
                # the single painted border, without moving the table/text.
                cursor = cell.firstCursorPosition()
                start = cursor.position() + 1  # after the zero-width row strut
                cursor.setPosition(start + 1)
                pad = cursor.charFormat()
                font = pad.font()
                # CSS centres the font box inside line-height, with 6px cell
                # padding and half the collapsed border on each side. A 23px
                # transparent strut was previously forcing the baseline down.
                metrics = QtGui.QFontMetricsF(font)
                half_leading = (font.pixelSize() * 1.65 - metrics.height()) / 2.0
                vertical_padding = cell_padding * .6 + .5 + half_leading
                fmt.setTopPadding(vertical_padding)
                fmt.setBottomPadding(vertical_padding)
                cell.setFormat(fmt)
                block_fmt = cursor.blockFormat()
                block_fmt.setLineHeight(metrics.height(), QtGui.QTextBlockFormat.FixedHeight.value)
                cursor.setBlockFormat(block_fmt)
                strut = QtGui.QTextCharFormat(pad)
                cursor.setPosition(start - 1)
                cursor.setPosition(start, QtGui.QTextCursor.KeepAnchor)
                cursor.setCharFormat(strut)
                font.setLetterSpacing(QtGui.QFont.AbsoluteSpacing,
                                      (cell_padding + 1.0) / 3.0
                                      - QtGui.QFontMetricsF(font).horizontalAdvance('\u00a0'))
                pad.setFont(font)
                cursor.setPosition(start)
                cursor.setPosition(start + 3, QtGui.QTextCursor.KeepAnchor)
                cursor.setCharFormat(pad)
        first = layout.blockBoundingRect(table.cellAt(0, 0).firstCursorPosition().block())
        if rows > 1:
            second = layout.blockBoundingRect(table.cellAt(1, 0).firstCursorPosition().block())
            row_height = second.y() - first.y()
        else:
            row_height = first.height()
        if row_height <= 1:
            continue
        top = first.y() - table.cellAt(0, 0).format().toTableCellFormat().topPadding()
        bottom = top + rows * row_height
        left = first.x()
        col_lines = []
        right = left
        for column in range(columns):
            block_rect = layout.blockBoundingRect(
                table.cellAt(0, column).firstCursorPosition().block())
            col_lines.append(block_rect.x())
            right = max(right, block_rect.x() + block_rect.width())
        if right - left <= 1 or bottom - top <= 1:
            continue
        row_lines = [top + index * row_height for index in range(rows + 1)]
        col_lines.append(right)
        rect = QtCore.QRectF(left, top, right - left, bottom - top)
        grid = TableGridOverlay(parent, rect, row_lines, col_lines, color)
        # Keep ownership with the grid so the normal detach path also destroys
        # these items. They are visual siblings to stay below native text.
        grid._backgrounds = []
        for row in range(rows):
            for column in range(columns):
                cell = table.cellAt(row, column)
                block = cell.firstCursorPosition().block()
                fmt = block.blockFormat()
                background = fmt.background()
                if background.style() == QtCore.Qt.NoBrush:
                    continue
                cell_rect = layout.blockBoundingRect(block)
                cell_rect.setY(cell_rect.y() - cell.format().toTableCellFormat().topPadding())
                cell_rect.setHeight(row_height)
                item = TableCellBackground(parent, cell_rect, background)
                item.setParent(grid)
                grid._backgrounds.append(item)
                fmt.clearBackground()
                QtGui.QTextCursor(block).setBlockFormat(fmt)
                cell_fmt = cell.format().toTableCellFormat()
                cell_fmt.clearBackground()
                cell.setFormat(cell_fmt)
        overlays.append(grid)
    return overlays


class QuoteBarOverlay(QtQuick.QQuickPaintedItem):
    """QQuickTextEdit paints cell backgrounds only behind text, not its full height."""

    def __init__(self, parent, rect, color):
        super().__init__(parent)
        self.setObjectName("quoteBar")
        self.setX(rect.x()); self.setY(rect.y())
        self.setWidth(rect.width()); self.setHeight(rect.height())
        self._color = color
        self.setAcceptedMouseButtons(QtCore.Qt.NoButton)

    def paint(self, painter):
        painter.fillRect(self.boundingRect(), self._color)


def attach_quote_bars(quick_document, document, color):
    parent = quick_document.parent()
    if not isinstance(parent, QtQuick.QQuickItem):
        return []
    layout = document.documentLayout()

    def bounds(table):
        bar = layout.blockBoundingRect(table.cellAt(0, 0).firstCursorPosition().block())
        body = table.cellAt(0, 1)
        block = body.firstCursorPosition().block()
        bottom = bar.y()
        while block.isValid() and block.position() <= body.lastCursorPosition().position():
            if block.text():
                rect = layout.blockBoundingRect(block)
                fmt = block.blockFormat()
                height = (fmt.lineHeight() * block.layout().lineCount()
                          if fmt.lineHeightType() == QtGui.QTextBlockFormat.FixedHeight.value else rect.height())
                bottom = max(bottom, rect.y() + height)
            block = block.next()
        for child in table.childFrames():
            if isinstance(child, QtGui.QTextTable) and child.format().boolProperty(QUOTE_TABLE_PROPERTY):
                bottom = max(bottom, bounds(child).bottom())
        bottom += body.format().toTableCellFormat().bottomPadding()
        return QtCore.QRectF(bar.x(), bar.y(), bar.width(), bottom - bar.y())

    return [QuoteBarOverlay(parent, bounds(table), color)
            for table in _iter_tables(document.rootFrame())
            if table.format().boolProperty(QUOTE_TABLE_PROPERTY)]


class CodeFrameOverlay(QtQuick.QQuickPaintedItem):
    """Background and border for fractional transcript code frames."""
    def __init__(self, parent, rect, header_height, palette):
        super().__init__(parent)
        self.setObjectName('codeFrame')
        self.setX(rect.x()); self.setY(rect.y())
        self.setWidth(rect.width()); self.setHeight(rect.height())
        self.setZ(-1)
        self.setAcceptedMouseButtons(QtCore.Qt.NoButton)
        self.header_height = header_height
        self.palette = palette

    def paint(self, painter):
        from .document import css_color
        painter.setRenderHint(QtGui.QPainter.Antialiasing)
        path = QtGui.QPainterPath()
        path.addRoundedRect(self.boundingRect().adjusted(.5,.5,-.5,-.5),7.5,7.5)
        painter.setClipPath(path)
        painter.fillRect(self.boundingRect(),css_color(self.palette.code_bg))
        if self.header_height:
            painter.fillRect(QtCore.QRectF(0,0,self.width(),self.header_height+1),
                             css_color(self.palette.code_head_bg))
            painter.fillRect(QtCore.QRectF(0,self.header_height,self.width(),1),
                             css_color(self.palette.code_border))
        painter.setClipping(False)
        painter.setBrush(QtCore.Qt.NoBrush)
        painter.setPen(QtGui.QPen(css_color(self.palette.code_border),1))
        painter.drawPath(path)


def attach_transcript_frames(quick_document, document, palette):
    from .transcript_layout import CODE_FRAME_PROPERTY
    parent = quick_document.parent()
    layout = document.documentLayout()
    codes, quotes = [], []
    def visit(frame):
        for child in frame.childFrames():
            fmt = child.frameFormat()
            rect = layout.frameBoundingRect(child)
            if not isinstance(child,QtGui.QTextTable) and fmt.boolProperty(QUOTE_TABLE_PROPERTY):
                rect.setTop(rect.top()+fmt.topMargin()-2)
                rect.setWidth(3)
                quotes.append(QuoteBarOverlay(parent,rect,QtGui.QColor(palette.border_strong)))
            if fmt.hasProperty(CODE_FRAME_PROPERTY):
                rect.setTop(rect.top()+fmt.topMargin()-1)
                rect.setBottom(rect.bottom()-fmt.bottomMargin()+13)
                header = child.firstCursorPosition().block().blockFormat().lineHeight() if fmt.boolProperty(CODE_FRAME_PROPERTY) else 0
                codes.append(CodeFrameOverlay(parent,rect,header,palette))
            visit(child)
    visit(document.rootFrame())
    return codes, quotes
