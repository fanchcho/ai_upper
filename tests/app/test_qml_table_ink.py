# 中文维护说明：验证 test_qml_table_ink 的既定行为；断言与产品语义一同维护。
"""A compressed column may wrap at glyph boundaries, but must not crop a glyph."""
import pytest
from utils.qt_compat import QtGui
from test_qml_context_menu import _build_window, _find_item, _pump

@pytest.fixture(scope='module')
def qapp():
    return QtGui.QGuiApplication.instance() or QtGui.QGuiApplication([])

@pytest.mark.parametrize('theme', ['dark', 'light'])
def test_compressed_cell_surface_contains_unbreakable_glyph(qapp, tmp_path, monkeypatch, theme):
    window, bridge, store, home, ticker, engine = _build_window(tmp_path, monkeypatch)
    try:
        window.setProperty('page', 'chat')
        bridge._settings.set_config({'theme': theme}); bridge._apply_theme()
        view = _find_item(window.contentItem(), 'bodyView')
        view.setWidth(90); bridge._body.set_width(90)
        bridge._body.set_markdown('| A | B | C |\n| --- | --- | --- |\n| one | two | three |\n| four | five | six |')
        bridge._body.attach(view.property('textDocument')); _pump(qapp, .2)
        contents = next(x for x in bridge._body._grids[0]._backgrounds if hasattr(x, 'documents'))
        for cell in contents.childItems():
            block = cell.document.begin()
            while block.isValid():
                for i in range(block.layout().lineCount()):
                    line = block.layout().lineAt(i)
                    assert cell.width() >= line.naturalTextRect().right(), (block.text(), cell.width(), line.naturalTextRect())
                block = block.next()
    finally:
        ticker.stop(); window.close(); engine.deleteLater()
