# 中文维护说明：实现 inline 对应的产品渲染或验证职责；边界见下方模块说明。
"""QML decorations for CSS inline boxes, retaining selectable document text.

The document's plain renderer remains a portable rich-text fallback. The QML
copy uses the original .md-inline box (1px border, 1px/5px padding, 4px radius)
and the Linux Electron disabled checkbox (13px, 2px radius). No glyph replaces
an interactive control: Markdown task inputs are disabled in the reference.
"""
import math
import struct
from fractions import Fraction
from utils.qt_compat import QtCore, QtGui, QtQuick
from .document import INLINE_CODE_PROPERTY, TASK_CHECKED_PROPERTY, css_color


CODE_METRICS_PROPERTY = int(QtGui.QTextFormat.UserProperty) + 82


def browser_font_metrics(font, device_scale=1.0):
    """Blink Linux ascent borrowing and hinted/unhinted x-height.

    FontMetrics::AscentDescentWithHacks borrows one ascent pixel when
    subpixel positioning rounds descent down. This is font-derived, not a
    page-position adjustment. Linux enables it above device scale 1.
    """
    raw = QtGui.QRawFont.fromFont(font)
    ascent, descent = math.floor(raw.ascent()+.5), math.floor(raw.descent()+.5)
    xheight = raw.xHeight()
    if device_scale > 1:
        if descent < raw.descent() and ascent >= 1:
            ascent -= 1
            descent += 1
        glyph = raw.glyphIndexesForString('x')[0]
        xheight = raw.pathForGlyph(glyph).boundingRect().height()
    return ascent, descent, xheight


def code_metrics(font, text, pixels):
    """Unhinted font-unit advances, truncated to CSS's 1/64px layout unit.

    The ASCII mono run has no contextual shaping. Other scripts keep Qt's
    shaping path; converting Unicode characters directly to glyphs loses it.
    """
    if not text or not text.isascii():
        return None
    raw = QtGui.QRawFont.fromFont(font)
    raw.setPixelSize(pixels)
    head, hhea, hmtx = (bytes(raw.fontTable(t)) for t in ('head', 'hhea', 'hmtx'))
    if not head or not hhea or not hmtx:
        return None
    units = struct.unpack_from('>H', head, 18)[0]
    count = struct.unpack_from('>H', hhea, 34)[0]
    glyphs = raw.glyphIndexesForString(text)
    if not all(glyphs):
        return None
    advances = [struct.unpack_from('>H', hmtx, min(g, count-1)*4)[0] * pixels / units
                for g in glyphs]
    return {'text': text, 'pixels': pixels, 'advances': advances,
            'width': math.floor(sum(advances) * 64) / 64}


def prepare_inline_boxes(document):
    """Apply CSS inline metrics before the QML copy is laid out."""
    edits = []
    block = document.begin()
    while block.isValid():
        for run in block.textFormats():
            if run.format.hasProperty(INLINE_CODE_PROPERTY):
                edits.append((block.position() + run.start, run.length, QtGui.QTextCharFormat(run.format)))
        if block.blockFormat().hasProperty(TASK_CHECKED_PROPERTY):
            # The parser preserves the p wrapper around GFM tasks, so deva's
            # li:has(> input) rule does not match: retain the bullet and 21px
            # list indent, then UA left margin 4, box 13, right margin 6, space.
            cursor = QtGui.QTextCursor(block)
            fmt = block.blockFormat()
            font = block.charFormat().font()
            column = 21.0 + 4.0 + 13.0 + 6.0 + QtGui.QFontMetricsF(font).horizontalAdvance(' ')
            indent = fmt.leftMargin() + fmt.textIndent()
            fmt.setLeftMargin(indent + column)
            fmt.setTextIndent(-column)
            fmt.setTabPositions([QtGui.QTextOption.Tab(25.0, QtGui.QTextOption.LeftTab),
                                 QtGui.QTextOption.Tab(column, QtGui.QTextOption.LeftTab)])
            cursor.setBlockFormat(fmt)
            cursor.setPosition(block.position())
            cursor.setPosition(block.position() + 3, QtGui.QTextCursor.KeepAnchor)
            hidden = QtGui.QTextCharFormat()
            hidden.setForeground(QtGui.QColor(0, 0, 0, 0))
            cursor.mergeCharFormat(hidden)
        block = block.next()
    cursor = QtGui.QTextCursor(document)
    cursor.beginEditBlock()
    for start, length, original in edits:
        fmt = QtGui.QTextCharFormat(original)
        font = fmt.font()
        # CSS font-size is fractional; point size expresses that exact value
        # at the document's logical DPI instead of rounding to integer pixels.
        dpi = document.documentLayout().paintDevice()
        dpi = dpi.logicalDpiY() if dpi else 96.0
        font.setPointSizeF(float(fmt.property(INLINE_CODE_PROPERTY)) * 72.0 / dpi)
        selection = QtGui.QTextCursor(document)
        selection.setPosition(start + 1)
        selection.setPosition(start + length - 1, QtGui.QTextCursor.KeepAnchor)
        info = code_metrics(font, selection.selectedText(), float(fmt.property(INLINE_CODE_PROPERTY)))
        if info:
            info['color'] = fmt.foreground().color().name(QtGui.QColor.HexArgb)
            natural = QtGui.QFontMetricsF(font).horizontalAdvance(info['text'])
            font.setLetterSpacing(QtGui.QFont.AbsoluteSpacing, (info['width'] - natural) / len(info['text']))
            fmt.setProperty(CODE_METRICS_PROPERTY, info)
            fmt.setForeground(QtGui.QColor(0, 0, 0, 0))
        fmt.setFont(font)
        fmt.clearBackground()
        cursor.setPosition(start)
        cursor.setPosition(start + length, QtGui.QTextCursor.KeepAnchor)
        cursor.setCharFormat(fmt)
        # Keep the existing EN SPACE text/copy semantics, but reserve the
        # actual CSS 5px padding + 1px border on each side.
        pad = QtGui.QTextCharFormat(fmt)
        pad_font = QtGui.QFont(font)
        pad_font.setLetterSpacing(QtGui.QFont.AbsoluteSpacing,
                                  6.0 - QtGui.QFontMetricsF(font).horizontalAdvance('\u2002'))
        pad.setFont(pad_font)
        for pos in (start, start + length - 1):
            side = 6.0
            if info and pos != start:
                side += info['width'] - QtGui.QFontMetricsF(font).horizontalAdvance(info['text'])
            pad_font.setLetterSpacing(QtGui.QFont.AbsoluteSpacing,
                                      side - QtGui.QFontMetricsF(QtGui.QFont(fmt.font())).horizontalAdvance('\u2002')
                                      + font.letterSpacing())
            pad.setFont(pad_font)
            cursor.setPosition(pos)
            cursor.setPosition(pos + 1, QtGui.QTextCursor.KeepAnchor)
            cursor.setCharFormat(pad)
    cursor.endEditBlock()


class _InlinePaint(QtQuick.QQuickPaintedItem):
    def __init__(self, owner):
        super().__init__(owner)
        self.owner = owner
        self.setAcceptedMouseButtons(QtCore.Qt.NoButton)

    def paint(self, painter):
        self.owner.paint(painter)


class InlineCodeBox(QtQuick.QQuickItem):
    def __init__(self, parent, rect, palette, font=None, info=None):
        super().__init__(parent)
        self.setObjectName('inlineCodeBox')
        self.setX(rect.x()); self.setY(rect.y())
        self.setWidth(rect.width()); self.setHeight(rect.height())
        self.setZ(-.25)
        self.setAcceptedMouseButtons(QtCore.Qt.NoButton)
        self._background = css_color(palette.bg_inset)
        self._border = css_color(palette.border)
        self._font, self._metrics = font, info
        # Keep the CSS border box fractional, but give its glyph/background
        # texture an integral physical extent. Otherwise Qt stretches the
        # rounded-up backing image to the smaller fractional item width.
        scale = self.window().devicePixelRatio() if self.window() else 1.0
        alignment = Fraction(scale).limit_denominator(64).denominator
        self._surface = _InlinePaint(self)
        self._surface.setWidth(math.ceil(rect.width()/alignment)*alignment)
        self._surface.setHeight(math.ceil(rect.height()/alignment)*alignment)

    def paint(self, painter):
        painter.setRenderHint(QtGui.QPainter.Antialiasing)
        painter.setBrush(self._background)
        painter.setPen(QtGui.QPen(self._border, 1))
        painter.drawRoundedRect(QtCore.QRectF(0, 0, self.width(), self.height()).adjusted(.5, .5, -.5, -.5), 3.5, 3.5)
        if self._metrics:
            info = self._metrics
            raw = QtGui.QRawFont.fromFont(self._font)
            raw.setPixelSize(info['pixels'])
            run = QtGui.QGlyphRun()
            run.setRawFont(raw)
            run.setGlyphIndexes(raw.glyphIndexesForString(info['text']))
            positions, x = [], 6.0
            for advance in info['advances']:
                positions.append(QtCore.QPointF(x, 2 + round(raw.ascent())))
                x += advance
            run.setPositions(positions)
            painter.setPen(QtGui.QColor(info['color']))
            painter.drawGlyphRun(QtCore.QPointF(), run)


class _CheckboxPaint(QtQuick.QQuickPaintedItem):
    def __init__(self, owner):
        super().__init__(owner)
        self.owner = owner
        self.setWidth(13); self.setHeight(13)
        self.setAcceptedMouseButtons(QtCore.Qt.NoButton)

    def paint(self, painter):
        window = self.window()
        scale = window.devicePixelRatio() if window else 1.0
        origin = self.owner.mapToScene(QtCore.QPointF())
        x, y = math.floor(origin.x()+.5), math.floor(origin.y()+.5)
        width = math.floor((x+13)*scale+.5)-math.floor(x*scale+.5)
        height = math.floor((y+13)*scale+.5)-math.floor(y*scale+.5)
        painter.setClipRect(QtCore.QRectF(0,0,width/scale,height/scale))
        painter.translate(self.owner._viewport_phase)
        self.owner.paint(painter, snap=False)


class TaskCheckbox(QtQuick.QQuickItem):
    def __init__(self, parent, rect, checked, dark):
        super().__init__(parent)
        self.setObjectName('taskCheckbox')
        self.setX(rect.x()); self.setY(rect.y())
        self.setWidth(13); self.setHeight(13)
        self.setAcceptedMouseButtons(QtCore.Qt.NoButton)
        self.checked, self.dark = checked, dark
        self._viewport_phase = QtCore.QPointF()
        self._painted = _CheckboxPaint(self)
        self.xChanged.connect(self._align_paint)
        self.yChanged.connect(self._align_paint)
        self.parentChanged.connect(self._align_paint)
        ancestor = self.parentItem()
        while ancestor is not None:
            ancestor.xChanged.connect(self._align_paint)
            ancestor.yChanged.connect(self._align_paint)
            ancestor = ancestor.parentItem()
        self._align_paint()

    def _align_paint(self):
        # NativeTheme receives a rounded CSS control rect before transforms.
        # Keep the DOM-equivalent logical box; only raster placement is snapped.
        origin = self.mapToScene(QtCore.QPointF())
        self._painted.setX(math.floor(origin.x() + .5) - origin.x())
        self._painted.setY(math.floor(origin.y() + .5) - origin.y())
        # A composited scroll viewport rasterizes from its enclosing physical
        # pixel. Keep that phase in the control's backing image; its own bounds
        # clip the leading partial pixel, as NativeTheme does in the layer.
        ancestor = self.parentItem()
        while ancestor is not None:
            if ancestor.inherits('QQuickFlickable'):
                point = ancestor.mapToScene(QtCore.QPointF())
                window = self.window()
                scale = window.devicePixelRatio() if window else 1.0
                self._viewport_phase = QtCore.QPointF(
                    math.floor(point.x()*scale)/scale-point.x(),
                    math.floor(point.y()*scale)/scale-point.y())
                break
            ancestor = ancestor.parentItem()
        window = self.window()
        scale = window.devicePixelRatio() if window else 1.0
        alignment = Fraction(scale).limit_denominator(64).denominator
        extent = math.ceil(13 / alignment) * alignment
        self._painted.setWidth(extent)
        self._painted.setHeight(extent)
        self._painted.update()

    def paint(self, painter, snap=True):
        transform = painter.worldTransform()
        if snap and transform.m11() and transform.m22():
            x, y = transform.dx()/transform.m11(), transform.dy()/transform.m22()
            painter.translate(math.floor(x+.5)-x, math.floor(y+.5)-y)
        painter.setRenderHint(QtGui.QPainter.Antialiasing)
        fill = '#757575' if self.dark else '#d1d1d1'
        border = fill
        if not self.checked:
            fill = '#3b3b3b' if self.dark else '#f8f8f8'
            border = '#626262' if self.dark else '#d0d0d0'
        # Chromium 130 NativeThemeBase: background inset .2; border inset .5,
        # both retain radius 2. Checked accent covers the full 13px square.
        painter.setPen(QtCore.Qt.NoPen)
        painter.setBrush(QtGui.QColor(fill))
        if self.checked:
            painter.drawRoundedRect(QtCore.QRectF(0, 0, 13, 13), 2, 2)
            pen = QtGui.QPen(QtGui.QColor('#3b3b3b' if self.dark else '#ededed'), 13 * .16)
            pen.setCapStyle(QtCore.Qt.FlatCap)
            pen.setJoinStyle(QtCore.Qt.MiterJoin)
            painter.setPen(pen)
            path = QtGui.QPainterPath(QtCore.QPointF(13 * .2, 13 * .5))
            path.lineTo(13 * .4, 13 * .7)
            path.lineTo(13 * .8, 13 * .2)
            painter.drawPath(path)
        else:
            painter.drawRoundedRect(QtCore.QRectF(.2, .2, 12.6, 12.6), 2, 2)
            painter.setBrush(QtCore.Qt.NoBrush)
            painter.setPen(QtGui.QPen(QtGui.QColor(border), 1))
            painter.drawRoundedRect(QtCore.QRectF(.5, .5, 12, 12), 2, 2)



class TaskBullet(QtQuick.QQuickPaintedItem):
    def __init__(self, parent, rect, color):
        super().__init__(parent)
        self.setObjectName('taskBullet')
        self.setX(rect.x()); self.setY(rect.y())
        self.setWidth(rect.width()); self.setHeight(rect.height())
        self.color = css_color(color)
        self.setAcceptedMouseButtons(QtCore.Qt.NoButton)

    def paint(self, painter):
        painter.setRenderHint(QtGui.QPainter.Antialiasing)
        painter.setPen(QtCore.Qt.NoPen); painter.setBrush(self.color)
        painter.drawEllipse(self.boundingRect())


def _x(line, position):
    value = line.cursorToX(position)
    return value[0] if isinstance(value, tuple) else value


def attach_inline_boxes(quick_document, document, style):
    parent = quick_document.parent()
    if not isinstance(parent, QtQuick.QQuickItem):
        return []
    document.size()
    layout = document.documentLayout()
    result = []
    block = document.begin()
    while block.isValid():
        rect = layout.blockBoundingRect(block)
        text_layout = block.layout()
        runs = []
        for run in block.textFormats():
            if not run.format.hasProperty(INLINE_CODE_PROPERTY):
                continue
            if runs and runs[-1][1] == run.start:
                runs[-1][1] += run.length
            else:
                runs.append([run.start, run.start + run.length, run.format.font(),
                             float(run.format.property(INLINE_CODE_PROPERTY)),
                             run.format.property(CODE_METRICS_PROPERTY)])
        for start, end, font, css_px, info in runs:
            # Blink's inline border box uses rounded primary-font bounds,
            # independently of the line's CJK fallback glyph extents.
            raw = QtGui.QRawFont.fromFont(font)
            raw.setPixelSize(css_px)
            ascent, descent = round(raw.ascent()), round(raw.descent())
            for index in range(text_layout.lineCount()):
                line = text_layout.lineAt(index)
                lo, hi = max(start, line.textStart()), min(end, line.textStart() + line.textLength())
                if hi <= lo:
                    continue
                x1, x2 = _x(line, lo), _x(line, hi)
                baseline = rect.y() + line.y() + line.ascent()
                box = QtCore.QRectF(rect.x() + x1, baseline - ascent - 2,
                                   x2 - x1, ascent + descent + 4)
                segment = info
                if info and (lo > start or hi < end):
                    text = info['text'][max(0, lo-start-1):min(len(info['text']), hi-start-1)]
                    segment = code_metrics(font, text, css_px)
                    if segment:
                        segment['color'] = info['color']
                result.append(InlineCodeBox(parent, box, style.palette, font, segment))
        if block.blockFormat().hasProperty(TASK_CHECKED_PROPERTY) and text_layout.lineCount():
            line = text_layout.lineAt(0)
            font = block.charFormat().font()
            _metrics = QtGui.QFontMetricsF(font)
            line_height = block.blockFormat().lineHeight()
            window = parent.window()
            ascent, descent, xheight = browser_font_metrics(font, window.devicePixelRatio() if window else 1)
            # Blink floors half-leading to a device-independent CSS pixel before
            # placing the baseline (verified at 1x/2x and fractional phases).
            import math
            baseline = rect.y() + math.floor((line_height - ascent - descent) / 2) + ascent
            # CSS vertical-align:middle aligns the control centre to baseline
            # minus half the parent's x-height, not the line box's centre.
            top = baseline - xheight / 2 - 6.5
            indent = block.blockFormat().leftMargin() + block.blockFormat().textIndent()
            result.append(TaskCheckbox(parent, QtCore.QRectF(rect.x() + indent + 25, top, 13, 13),
                                       block.blockFormat().boolProperty(TASK_CHECKED_PROPERTY), style.dark))
            result.append(TaskBullet(parent, QtCore.QRectF(rect.x() + indent + 7, baseline - 7, 4, 4),
                                     style.palette.fg_subtle))
        block = block.next()
    return result
