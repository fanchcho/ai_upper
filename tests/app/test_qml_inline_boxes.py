# 中文维护说明：验证 test_qml_inline_boxes 的既定行为；断言与产品语义一同维护。
"""Real QML inline painting, measured boxes and selectable source text."""
import pytest
from utils.qt_compat import QtGui, QtCore
from test_qml_context_menu import _build_window, _find_item, _pump


@pytest.fixture(scope='module')
def qapp():
    return QtGui.QGuiApplication.instance() or QtGui.QGuiApplication([])


@pytest.mark.parametrize('dark', [False, True])
def test_inline_css_boxes_and_disabled_tasks(qapp, tmp_path, monkeypatch, dark):
    window, bridge, store, home, ticker, engine = _build_window(tmp_path, monkeypatch)
    try:
        view = _find_item(window.contentItem(), 'bodyView')
        bridge._body.set_theme(dark)
        bridge._body.set_markdown('Before `code` after\n\n- [x] done\n- [ ] todo')
        doc = bridge._body.attach(view.property('textDocument'))
        _pump(qapp, .3)
        boxes = bridge._body._inline_boxes
        codes = [x for x in boxes if x.objectName() == 'inlineCodeBox']
        tasks = [x for x in boxes if x.objectName() == 'taskCheckbox']
        bullets = [x for x in boxes if x.objectName() == 'taskBullet']
        assert len(codes) == 1
        assert len(tasks) == len(bullets) == 2
        assert [(x.width(), x.height(), x.checked) for x in tasks] == [(13, 13, True), (13, 13, False)]
        assert tasks[0].x() == 25  # 21px list indent + UA left margin 4
        task_block = doc.find('done').block()
        # True Chromium DOM: 23.1px line-height -> baseline 16, x-height 8;
        # checkbox top is baseline - 8/2 - 13/2 = 5.5 within the line.
        from pinned_fonts import backend_metrics
        assert tasks[0].y() - doc.documentLayout().blockBoundingRect(task_block).y() == backend_metrics()['task_line_top']
        assert 'code' in doc.toPlainText() and 'done' in doc.toPlainText()
        code = codes[0]
        image = QtGui.QImage(int(code.width()) + 1, int(code.height()) + 1, QtGui.QImage.Format_ARGB32)
        image.fill(QtCore.Qt.transparent)
        painter = QtGui.QPainter(image); code.paint(painter); painter.end()
        assert image.pixelColor(0, 0).alpha() == 0, '4px rounded corner must stay transparent'
        palette = bridge._body.palette
        assert image.pixelColor(int(code.width() / 2), 4).name() == palette.bg_inset
        assert image.pixelColor(8, 0).name() == palette.border
        # Reattach must dispose the old painted items and regenerate one set.
        old = list(boxes)
        bridge._body.attach(view.property('textDocument'))
        assert all(x.parentItem() is None for x in old)
        assert len(bridge._body._inline_boxes) == 5
    finally:
        ticker.stop(); window.close(); engine.deleteLater()


def test_fractional_code_texture_keeps_glyph_advances(qapp):
    """A fractional CSS width must not compress an integer backing texture."""
    from PySide6.QtCore import QRectF
    from PySide6.QtQuick import QQuickItem
    from markdown.inline import InlineCodeBox
    from markdown.document import BodyStyle
    parent = QQuickItem()
    item = InlineCodeBox(parent, QRectF(0, 0, 73.984375, 18), BodyStyle().palette)
    assert item.width() == 73.984375
    assert item._surface.width() == 74
    assert item._surface.height() == 18
    assert item._surface.scale() == 1
