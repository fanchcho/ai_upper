# 中文维护说明：验证 test_table_cff_width 的既定行为；断言与产品语义一同维护。
"""CFF max-content widths keep FreeType precision until CSS layout rounding."""
from test_qml_context_menu import qapp as qapp
from utils.qt_compat import QtGui
from markdown.document import _Renderer, BodyStyle


def test_cff_cell_width_uses_font_units_before_css_rounding(qapp):
    # The app's shipped CJK family may be supplied by fontconfig at runtime.
    # Use an available CFF font; the exact glyphs and units drive the assertion.
    font = QtGui.QFont('Noto Sans CJK SC'); font.setPixelSize(13)
    raw = QtGui.QRawFont.fromFont(font)
    assert bytes(raw.fontTable('CFF ')), 'The reference CJK font must be loaded'
    doc = QtGui.QTextDocument(); renderer = _Renderer(doc, BodyStyle(),600,None)
    fmt = QtGui.QTextCharFormat(); fmt.setFont(font)
    assert renderer._measure_cell_width([{'type':'text','text':'类型'}],fmt) == 26.015625
    assert renderer._measure_cell_width([{'type':'text','text':'项目用途与运行方式'}],fmt) == 117.015625
