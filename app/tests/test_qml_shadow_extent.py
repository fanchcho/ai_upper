"""Shadow canvas retains blur support when theme or blur parameters change."""
from pathlib import Path
from PySide6.QtCore import QUrl
from PySide6.QtQml import QQmlEngine, QQmlComponent
from test_qml_inline_boxes import qapp


def test_shadow_canvas_tracks_kernel_and_offset(qapp):
    engine = QQmlEngine()
    component = QQmlComponent(engine, QUrl.fromLocalFile(str(Path('app/src/qml/SoftShadow.qml').resolve())))
    item = component.create()
    assert item is not None, component.errors()
    try:
        item.setProperty('blur',30)
        item.setProperty('offsetY',8)
        assert item.property('pad') == 53
        item.setProperty('blur',24)
        item.setProperty('offsetY',6)
        assert item.property('pad') == 42
        item.setProperty('offsetY',-6)
        assert item.property('pad') == 42
    finally:
        item.deleteLater()
        engine.deleteLater()
