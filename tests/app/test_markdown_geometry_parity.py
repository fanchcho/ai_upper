# 中文维护说明：验证 test_markdown_geometry_parity 的既定行为；断言与产品语义一同维护。
"""CSS block margins must affect layout, including QTextTable tail blocks."""
import pytest
from markdown.document import BodyStyle, render_markdown
from utils.qt_compat import QtGui


@pytest.fixture(scope='module')
def qapp():
    return QtGui.QGuiApplication.instance() or QtGui.QGuiApplication([])


def layout(markdown):
    doc = QtGui.QTextDocument()
    doc.setTextWidth(696)
    render_markdown(doc, markdown, BodyStyle(), 696)
    doc.size()
    return doc, doc.documentLayout()


def test_paragraph_margin_survives_table_insertion(qapp):
    alone, a = layout('| A | B |\n| --- | --- |\n| one | two |')
    following, b = layout('Before\n\n| A | B |\n| --- | --- |\n| one | two |')
    first_a = a.frameBoundingRect(alone.rootFrame().childFrames()[0]).y()
    first_b = b.frameBoundingRect(following.rootFrame().childFrames()[0]).y()
    # 14 * 1.65 is represented in Qt's 1/64px layout units, then the CSS
    # paragraph's 12px bottom margin. Border geometry is identical in both.
    assert first_b - first_a == pytest.approx(23.09375 + 12, abs=.02)


def test_nested_quote_rule_gap_enters_layout(qapp):
    plain, p = layout('> Outer\n>\n> > Inner\n\n---\n\nAfter')
    qt_layout = p
    quote, rule = plain.rootFrame().childFrames()
    inner = quote.childFrames()[0]
    inner_text = inner.cellAt(0, 1).firstCursorPosition().block()
    # CSS: final nested paragraph line + nested padding-bottom 2 + outer 2.
    visual_bottom = qt_layout.blockBoundingRect(inner_text).y() + 23.09375 + 4
    rule_rect = qt_layout.frameBoundingRect(rule)
    # QTextTable quantises its row extent to integer px; no compensating move.
    assert rule_rect.y() - visual_bottom == pytest.approx(16, abs=.25)
    after_y = qt_layout.blockBoundingRect(plain.lastBlock()).y()
    assert after_y - rule_rect.bottom() == pytest.approx(16, abs=.02)
