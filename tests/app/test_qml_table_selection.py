# 中文维护说明：验证 test_qml_table_selection 的既定行为；断言与产品语义一同维护。
"""Fractional wrapped rows and real rectangular table gestures."""
import pytest
from utils.qt_compat import QtCore, QtGui
from test_qml_context_menu import _build_window, _find_item, _pump

@pytest.fixture(scope='module')
def qapp():
    return QtGui.QGuiApplication.instance() or QtGui.QGuiApplication([])

@pytest.mark.parametrize('width', [600, 90])
@pytest.mark.parametrize('theme', ['dark', 'light'])
def test_rectangle_mouse_selection_excludes_next_row_first_cell(qapp, tmp_path, monkeypatch, width, theme):
    from PySide6.QtTest import QTest
    window, bridge, store, home, ticker, engine = _build_window(tmp_path, monkeypatch)
    try:
        window.setProperty('page', 'chat')
        bridge._settings.set_config({'theme': theme}); bridge._apply_theme()
        view = _find_item(window.contentItem(), 'bodyView')
        view.setWidth(width); bridge._body.set_width(width)
        bridge._body.set_markdown('| A | B | C |\n| --- | --- | --- |\n| one | two | three |\n| four | five | six |')
        bridge._body.attach(view.property('textDocument')); _pump(qapp, .2)
        selection = _find_item(window.contentItem(), 'tableSelection')
        assert selection is not None
        start = selection.cellRect(1, 1).center()
        end = selection.cellRect(2, 2).center()
        a = selection.mapToScene(start).toPoint(); z = selection.mapToScene(end).toPoint()
        QTest.mousePress(window, QtCore.Qt.LeftButton, QtCore.Qt.NoModifier, a)
        QTest.mouseMove(window, z, 50)
        QTest.mouseRelease(window, QtCore.Qt.LeftButton, QtCore.Qt.NoModifier, z)
        _pump(qapp, .1)
        assert selection.selectedText == 'two\tthree\nfive\tsix'
        assert selection.selectedCells == [[1, 1], [1, 2], [2, 1], [2, 2]]
        selection.copy()
        assert qapp.clipboard().text() == selection.selectedText
        if width == 90:
            grid = bridge._body._grids[0]
            # Every extra wrapped line adds the 1/64px CSS line box, not 35px.
            for height in [b-a for a,b in zip(grid._row_lines, grid._row_lines[1:])]:
                assert (height - 13) / 21.4375 == round((height - 13) / 21.4375)
    finally:
        ticker.stop(); window.close(); engine.deleteLater()


@pytest.mark.parametrize('hinted', [False, True])
def test_multiblock_cell_retains_fractional_lines_and_paragraph_text(qapp, monkeypatch, hinted):
    from markdown.document import render_markdown, _Renderer
    from markdown.table_rows import prepare_table_rows, ROW_DATA
    if hinted:
        original = _Renderer.font
        def hinted_font(self, *args, **kwargs):
            font = original(self, *args, **kwargs)
            font.setHintingPreference(QtGui.QFont.PreferFullHinting)
            return font
        monkeypatch.setattr(_Renderer, 'font', hinted_font)
    doc = QtGui.QTextDocument()
    render_markdown(doc, '| A | B |\n| --- | --- |\n| one | two |', content_width=300)
    doc.setTextWidth(300)
    table = next(f for f in doc.rootFrame().childFrames() if isinstance(f, QtGui.QTextTable))
    cursor = table.cellAt(1, 1).lastCursorPosition()
    cursor.insertBlock(); cursor.insertText('two')
    prepare_table_rows(doc, 1)
    data = doc.begin().blockFormat().property(ROW_DATA)
    assert data['independent']
    assert data['heights'] == [34.4375, 13 + 2 * 21.4375]
    assert doc._fractional_cells[0][1][1].toPlainText() == 'two\ntwo'
