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
        # CSS 34.45px already includes the shared 1px border. Qt's row
        # allocation rounds it to 34; retaining the cell border made it 35.
        assert grid._row_lines[1] - grid._row_lines[0] == 34
        doc = view.property('textDocument').textDocument()
        table = doc.rootFrame().childFrames()[0]
        block = table.cellAt(0, 0).firstCursorPosition().block()
        line = block.layout().lineAt(0)
        def x(pos):
            v = line.cursorToX(pos)
            return v[0] if isinstance(v, tuple) else v
        assert x(4) - x(1) == pytest.approx(11, abs=.03)
    finally:
        ticker.stop(); window.close(); engine.deleteLater()
