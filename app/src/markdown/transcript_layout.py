# 中文维护说明：实现 transcript_layout 对应的产品渲染或验证职责；边界见下方模块说明。
"""CSS message/quote/code frames used by structured conversation transcripts.

Generated speaker headings are application chrome, not Markdown h2 elements.
Borderless QTextFrame retains fractional child heights, unlike QTextTable.
"""
import math
from utils.qt_compat import QtGui
from .document import CODE_LANGUAGE_PROPERTY, QUOTE_TABLE_PROPERTY

CODE_FRAME_PROPERTY = int(QtGui.QTextFormat.UserProperty) + 83


def _height(value):
    return math.floor(value * 64) / 64


def _zero(cursor):
    fmt = QtGui.QTextBlockFormat()
    fmt.setLineHeight(0, QtGui.QTextBlockFormat.FixedHeight.value)
    cursor.setBlockFormat(fmt)


def message(renderer, cursor, block):
    if not cursor.block().text():
        _zero(cursor)
    fmt = QtGui.QTextFrameFormat()
    fmt.setMargin(0)
    fmt.setTopMargin(20 if renderer._has_content else 0)
    frame = cursor.insertFrame(fmt)
    _zero(cursor)
    renderer._has_content = False
    renderer._pending_top = 0
    previous = getattr(renderer, '_transcript', False)
    renderer._transcript = True
    if block['role'] == 'user':
        fmt.setTopMargin(fmt.topMargin() + 10)
        fmt.setBottomMargin(10)
        frame.setFrameFormat(fmt)
        # Preserve attachment Markdown; plain user messages use .cf-msg__text.
        if '![' in block['source']:
            renderer.render_blocks(block['children'], cursor)
        else:
            font = QtGui.QFont(renderer.font(13.5 * renderer.style.scale))
            font.setPointSizeF(13.5 * renderer.style.scale * 72 / 96)
            char = QtGui.QTextCharFormat()
            char.setFont(font)
            char.setForeground(renderer.color(renderer.palette.fg))
            paragraph = QtGui.QTextBlockFormat()
            paragraph.setLineHeight(_height(13.5 * renderer.style.scale * 1.62),
                                    QtGui.QTextBlockFormat.FixedHeight.value)
            cursor.setBlockFormat(paragraph)
            cursor.insertText(block['source'].replace('\n', '\u2028'), char)
    else:
        paragraph = QtGui.QTextBlockFormat()
        paragraph.setLineHeight(13 * 1.5, QtGui.QTextBlockFormat.FixedHeight.value)
        paragraph.setBottomMargin(3)
        cursor.setBlockFormat(paragraph)
        char = QtGui.QTextCharFormat()
        char.setFont(renderer.font(13, bold=True))
        char.setForeground(renderer.color(renderer.palette.fg))
        cursor.insertText(block['label'], char)
        renderer._has_content = True
        renderer.render_blocks(block['children'], cursor)
    renderer._transcript = previous
    cursor.setPosition(frame.lastPosition() + 1)
    _zero(cursor)
    renderer._has_content = True
    renderer._pending_top = 0


def quote(renderer, cursor, block):
    fmt = QtGui.QTextFrameFormat()
    fmt.setMargin(0)
    fmt.setTopMargin(max(renderer._pending_top, cursor.blockFormat().bottomMargin()) + 2)
    fmt.setBottomMargin(2)
    fmt.setLeftMargin(3 + 12)
    fmt.setProperty(QUOTE_TABLE_PROPERTY, True)
    frame = cursor.insertFrame(fmt)
    _zero(cursor)
    renderer._has_content = False
    renderer._pending_top = 0
    previous = renderer._quote_text
    renderer._quote_text = True
    renderer.render_blocks(block['children'], cursor)
    paragraph = cursor.blockFormat()
    paragraph.setBottomMargin(0)
    cursor.setBlockFormat(paragraph)
    renderer._quote_text = previous
    cursor.setPosition(frame.lastPosition() + 1)
    _zero(cursor)
    renderer._has_content = False
    renderer._pending_top = 12 * renderer.style.scale


def code(renderer, cursor, block):
    text = str(block.get('text') or '')
    language = str(block.get('language') or '').strip().lower()
    pixels = 12.5 * renderer.style.scale
    font = QtGui.QFont(renderer.font(pixels, mono=True))
    font.setPointSizeF(pixels * 72 / 96)
    lines = text.split('\n')
    if max(QtGui.QFontMetricsF(font).horizontalAdvance(line) for line in lines) + 26 > renderer.content_width:
        # Preserve the existing independently scrollable code viewport.
        return False
    fmt = QtGui.QTextFrameFormat()
    fmt.setMargin(0)
    fmt.setTopMargin(max(renderer._pending_top, cursor.blockFormat().bottomMargin()) + 1)
    # Last child margins are omitted by QTextFrame: padding, border, CSS margin.
    fmt.setBottomMargin(12 + 1 + 12 * renderer.style.scale)
    fmt.setLeftMargin(13)
    fmt.setRightMargin(13)
    fmt.setProperty(CODE_FRAME_PROPERTY, bool(language))
    frame = cursor.insertFrame(fmt)
    _zero(cursor)
    renderer._pending_top = 0
    char = QtGui.QTextCharFormat()
    char.setForeground(renderer.color(renderer.palette.fg))
    if language:
        paragraph = QtGui.QTextBlockFormat()
        # Header: normal 11px button font box + 2px padding/border on either
        # side, 4px vertical head padding, then the bottom border.
        from .inline import browser_font_metrics
        label_font = renderer.font(11)
        ascent, descent, _ = browser_font_metrics(label_font)
        header_height = ascent + descent + 4 + 2 + 8 + 1
        paragraph.setLineHeight(header_height, QtGui.QTextBlockFormat.FixedHeight.value)
        cursor.setBlockFormat(paragraph)
        char.setFont(renderer.font(11 * renderer.style.scale, mono=True))
        cursor.insertText(language, char)
        cursor.insertBlock()
    char.setFont(font)
    for index, line in enumerate(lines):
        if index:
            cursor.insertBlock()
        paragraph = QtGui.QTextBlockFormat()
        paragraph.setLineHeight(_height(pixels * 1.55), QtGui.QTextBlockFormat.FixedHeight.value)
        paragraph.setTopMargin(12 if index == 0 else 0)
        paragraph.setNonBreakableLines(True)
        paragraph.setProperty(CODE_LANGUAGE_PROPERTY, language)
        cursor.setBlockFormat(paragraph)
        cursor.insertText(line, char)
    cursor.setPosition(frame.lastPosition() + 1)
    _zero(cursor)
    renderer._has_content = False
    renderer._pending_top = 12 * renderer.style.scale
    return True
