# 中文维护说明：验证 test_transcript_geometry 的既定行为；断言与产品语义一同维护。
"""Generated message chrome must not change the fractional Markdown geometry."""
import json
from pathlib import Path
from utils.qt_compat import QtCore, QtGui
from mvvm.models.chat_models import Message
from qml_shell_sessions import transcript_markdown, TurnState
from test_qml_context_menu import qapp as qapp, _build_window, _find_item, _pump


def test_message_metadata_does_not_guess_user_headings():
    text = transcript_markdown([Message(role='assistant', content='## You\n\nLiteral heading')], lang='en')
    assert str(text) == '## Assistant\n\n## You\n\nLiteral heading'
    assert text.sections == (('assistant', 'Assistant', '## You\n\nLiteral heading'),)
    turn = TurnState(text, 'Question')
    combined = turn.markdown(lang='en')
    assert combined.sections[0] == text.sections[0]
    assert combined.sections[1][0] == 'user'
    assert combined.sections[2][0] == 'assistant'


def test_real_transcript_fractional_table_and_inline_boxes(qapp, tmp_path, monkeypatch):
    window, bridge, store, home, ticker, engine = _build_window(tmp_path, monkeypatch)
    try:
        view = _find_item(window.contentItem(), 'bodyView')
        data = json.loads((Path(__file__).with_name('fixtures') / 'body_geometry_messages.json').read_text(encoding="utf-8"))
        messages = [Message(**row) for row in data]
        bridge._body.set_markdown(transcript_markdown(messages, lang='en'))
        doc = bridge._body.attach(view.property('textDocument'))
        bridge.scrollBottom()
        _pump(qapp, .3)
        # Same fixture as the true Electron page. Its CSS boxes sum to this
        # fractional content height; scrollHeight rounds only the outer extent.
        assert view.property('implicitHeight') == 844.359375
        assert view.mapToScene(QtCore.QPointF()).y() == -219
        grid = bridge._body._grids[0]
        assert grid._row_lines == [305.984375,340.421875,374.859375,409.296875,443.734375]
        codes = [o for o in bridge._body._inline_boxes if o.objectName() == 'inlineCodeBox']
        tasks = [o for o in bridge._body._inline_boxes if o.objectName() == 'taskCheckbox']
        assert codes[0].mapToScene(QtCore.QPointF()) == QtCore.QPointF(499,129.921875)
        assert codes[0].width() == 73.984375
        from pinned_fonts import backend_metrics
        assert tasks[0].mapToScene(QtCore.QPointF()) == QtCore.QPointF(513,backend_metrics()['transcript_task_y'])
        # Select through the first two table data rows; text remains native.
        cursor = doc.find('README.md')
        end = doc.find('src/').selectionEnd()
        cursor.setPosition(end,QtGui.QTextCursor.KeepAnchor)
        assert 'README.md' in cursor.selectedText() and 'src/' in cursor.selectedText()
    finally:
        ticker.stop(); window.close(); engine.deleteLater()
