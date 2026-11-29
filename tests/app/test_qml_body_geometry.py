# 中文维护说明：验证 test_qml_body_geometry 的既定行为；断言与产品语义一同维护。
"""Body viewport and painted table geometry follow the reference box model."""
import pytest
from utils.qt_compat import QtGui
from test_qml_context_menu import _build_window, _find_item, _pump


@pytest.fixture(scope='module')
def qapp():
    return QtGui.QGuiApplication.instance() or QtGui.QGuiApplication([])


def test_viewport_and_table_do_not_double_count_css_border(qapp, tmp_path, monkeypatch):
    window, bridge, store, home, ticker, engine = _build_window(tmp_path, monkeypatch)
    try:
        view = _find_item(window.contentItem(), 'bodyView')
        scroller = _find_item(window.contentItem(), 'bodyScroll')
        composer = _find_item(window.contentItem(), 'composer')
        bridge._body.set_markdown('| A | B |\n| --- | --- |\n| one | two |')
        bridge._body.attach(view.property('textDocument'))
        _pump(qapp, .3)
        assert scroller.y() == 26 + 8 * 2 + 1
        assert scroller.y() + scroller.height() == composer.y() - 1
        assert view.x() == (scroller.width() - 8 - 780) / 2 + 20 + 32 + 12
        grid = bridge._body._grids[0]
        assert grid.x() == 0
        assert grid._row_lines == [0, 34.4375, 68.875]
        doc = view.property('textDocument').textDocument()
        from markdown.table_rows import ROW_DATA
        block = doc.begin()
        assert block.blockFormat().property(ROW_DATA)['rows'] == 2
        line = block.layout().lineAt(0)
        def x(pos):
            v = line.cursorToX(pos)
            return v[0] if isinstance(v, tuple) else v
        assert x(1) - x(0) == 11
        assert block.text() == '\tA\tB'
        assert block.next().text() == '\tone\ttwo'
        cursor = QtGui.QTextCursor(doc)
        cursor.select(QtGui.QTextCursor.Document)
        assert 'one\ttwo' in cursor.selectedText()
    finally:
        ticker.stop(); window.close(); engine.deleteLater()


def test_four_fractional_rows_keep_text_selection(qapp, tmp_path, monkeypatch):
    window, bridge, store, home, ticker, engine = _build_window(tmp_path, monkeypatch)
    try:
        view = _find_item(window.contentItem(), 'bodyView')
        bridge._body.set_markdown('| A | B |\n| --- | ---: |\n| one | two |\n| three | four |\n| five | six |')
        doc = bridge._body.attach(view.property('textDocument'))
        _pump(qapp, .3)
        grid = bridge._body._grids[0]
        assert grid._row_lines == [0, 34.4375, 68.875, 103.3125, 137.75]
        from markdown.table_rows import ROW_DATA
        block = doc.begin()
        for index in range(4):
            data = block.blockFormat().property(ROW_DATA)
            assert data['row'] == index
            assert data['height'] == 34.4375
            assert data['header'] == (index == 0)
            assert len(data['widths']) == 2
            assert sum(data['widths']) == grid.width()
            assert block.blockFormat().tabPositions()[1].type == QtGui.QTextOption.RightTab
            assert doc.documentLayout().blockBoundingRect(block).y() == index * 34.4375
            cursor = QtGui.QTextCursor(block)
            cursor.select(QtGui.QTextCursor.BlockUnderCursor)
            assert block.text().strip() in cursor.selectedText()
            block = block.next()
    finally:
        ticker.stop(); window.close(); engine.deleteLater()


def test_narrow_table_keeps_independent_cell_wrapping(qapp):
    from markdown.document import render_markdown
    from markdown.table_rows import prepare_table_rows
    doc=QtGui.QTextDocument()
    render_markdown(doc,'| A | B |\n| --- | --- |\n| long long long long text | another long long long cell |',content_width=90)
    prepare_table_rows(doc,1)
    tables=[f for f in doc.rootFrame().childFrames() if isinstance(f,QtGui.QTextTable)]
    assert len(tables)==1
    assert tables[0].columns()==2
    assert 'long long' in tables[0].cellAt(1,0).firstCursorPosition().block().text()
