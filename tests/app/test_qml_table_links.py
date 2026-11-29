# 中文维护说明：验证 test_qml_table_links 的既定行为；断言与产品语义一同维护。
"""Rectangle selection must not consume an ordinary Markdown link click."""
import pytest
from utils.qt_compat import QtCore, QtGui
from test_qml_context_menu import _build_window, _find_item, _pump

@pytest.fixture(scope='module')
def qapp():
    return QtGui.QGuiApplication.instance() or QtGui.QGuiApplication([])

@pytest.mark.parametrize('width', [600, 90])
def test_table_link_click_survives_rectangle_selection(qapp, tmp_path, monkeypatch, width):
    from PySide6.QtTest import QTest
    opened = []
    monkeypatch.setattr('qml_shell._open_external', lambda url: opened.append(url) or True)
    window, bridge, store, home, ticker, engine = _build_window(tmp_path, monkeypatch)
    try:
        window.setProperty('page', 'chat')
        view = _find_item(window.contentItem(), 'bodyView')
        view.setWidth(width); bridge._body.set_width(width)
        bridge._body.set_markdown('| A | B | C |\n| --- | --- | --- |\n| one | [x](https://example.com/table) | three |')
        bridge._body.attach(view.property('textDocument')); _pump(qapp, .2)
        grid = bridge._body._grids[0]
        contents = next((x for x in grid._backgrounds if hasattr(x, 'documents')), None)
        if contents is not None:
            cell = contents.childItems()[4]  # first body row, second column
            line = cell.document.begin().layout().lineAt(0)
            point = cell.mapToScene(line.naturalTextRect().center()).toPoint()
        else:
            doc = view.property('textDocument').textDocument()
            cursor = doc.find('x')
            point = view.mapToScene(view.positionToRectangle(cursor.selectionStart()).center()).toPoint()
        QTest.mouseClick(window, QtCore.Qt.LeftButton, QtCore.Qt.NoModifier, point)
        _pump(qapp, .1)
        assert opened == ['https://example.com/table']
    finally:
        ticker.stop(); window.close(); engine.deleteLater()
