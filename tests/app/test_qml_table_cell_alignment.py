# 中文维护说明：验证 test_qml_table_cell_alignment 的既定行为；断言与产品语义一同维护。
"""UA table-cell vertical-align:middle after independent column wrapping."""
import pytest
from utils.qt_compat import QtGui
from test_qml_context_menu import _build_window, _find_item, _pump

@pytest.fixture(scope='module')
def qapp():
    return QtGui.QGuiApplication.instance() or QtGui.QGuiApplication([])

@pytest.mark.parametrize('theme', ['dark', 'light'])
def test_wrapped_cell_content_is_centered_in_its_row(qapp, tmp_path, monkeypatch, theme):
    window, bridge, store, home, ticker, engine = _build_window(tmp_path, monkeypatch)
    try:
        window.setProperty('page', 'chat')
        bridge._settings.set_config({'theme': theme}); bridge._apply_theme()
        view = _find_item(window.contentItem(), 'bodyView')
        view.setWidth(90); bridge._body.set_width(90)
        bridge._body.set_markdown('| A | B | C |\n| --- | --- | --- |\n| one | two | three |\n| four | five | six |')
        bridge._body.attach(view.property('textDocument')); _pump(qapp, .2)
        grid = bridge._body._grids[0]
        contents = next(x for x in grid._backgrounds if hasattr(x, 'documents'))
        heights = [b-a for a,b in zip(grid._row_lines, grid._row_lines[1:])]
        for index, cell in enumerate(contents.childItems()):
            row = index // 3
            assert cell.y() == sum(heights[:row]) + (heights[row] - cell.document.size().height()) / 2
    finally:
        ticker.stop(); window.close(); engine.deleteLater()
