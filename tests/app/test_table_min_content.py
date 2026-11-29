# 中文维护说明：验证 test_table_min_content 的既定行为；断言与产品语义一同维护。
"""Auto table layout must not compress below breakable glyph min-content."""
import pytest
from utils.qt_compat import QtGui
from markdown.document import render_markdown

@pytest.fixture(scope='module')
def qapp():
    return QtGui.QGuiApplication.instance() or QtGui.QGuiApplication([])

def widths(size):
    doc = QtGui.QTextDocument()
    render_markdown(doc, '| A | B | C |\n| --- | --- | --- |\n| one | two | three |\n| four | five | six |', content_width=size)
    table = next(f for f in doc.rootFrame().childFrames() if isinstance(f, QtGui.QTextTable))
    return [w.rawValue() for w in table.format().columnWidthConstraints()]

def test_min_content_overflows_instead_of_clipping_glyphs(qapp):
    assert widths(90) == [31.0625, 31.625, 30.546875]

def test_intermediate_width_stays_between_intrinsic_limits(qapp):
    minimum = widths(90)
    preferred = widths(600)
    actual = widths(110)
    # The real Electron 110px viewport includes two outer half borders.
    assert actual == [35.734375, 35.484375, 37.78125]
    assert sum(actual) == 109
    assert all(a <= b <= c for a,b,c in zip(minimum, actual, preferred))

def test_preferred_width_uses_shaped_advances_not_ink_overhang(qapp):
    assert widths(600) == [47.125, 44.890625, 55.40625]

def test_compressed_columns_wrap_even_with_outer_border_room(qapp):
    from markdown.table_rows import prepare_table_rows, ROW_DATA
    doc = QtGui.QTextDocument()
    render_markdown(doc, '| A | B | C |\n| --- | --- | --- |\n| one | two | three |\n| four | five | six |', content_width=110)
    doc.setTextWidth(110)
    prepare_table_rows(doc, 1)
    block = doc.begin()
    rows = []
    while block.isValid():
        data = block.blockFormat().property(ROW_DATA)
        if data:
            rows.append(data)
        block = block.next()
    assert [r['height'] for r in rows] == [34.4375, 77.3125, 77.3125]
    assert all(r['independent'] for r in rows)

def test_ink_overhang_does_not_wrap_a_fitting_preferred_cell(qapp):
    from markdown.table_rows import prepare_table_rows
    doc = QtGui.QTextDocument()
    render_markdown(doc, '| A | B | C |\n| --- | --- | --- |\n| one | two | three |\n| four | five | six |', content_width=600)
    doc.setTextWidth(600)
    prepare_table_rows(doc, 1)
    cell = doc._fractional_cells[0][2][0]
    assert cell.toPlainText() == 'four'
    assert cell.begin().layout().lineCount() == 1
