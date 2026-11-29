# 中文维护说明：验证 test_qml_shadow_extent 的既定行为；断言与产品语义一同维护。
"""Shadow canvas retains blur support when theme or blur parameters change."""
from pathlib import Path
from PySide6.QtCore import QUrl
from PySide6.QtQml import QQmlEngine, QQmlComponent
from test_qml_inline_boxes import qapp as qapp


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


def test_dark_shadow_tail_survives_canvas_boundary(qapp, tmp_path):
    from PySide6.QtQuick import QQuickView
    from PySide6.QtTest import QTest
    qml = tmp_path / 'shadow.qml'
    module = Path('app/src/qml').resolve().as_uri()
    qml.write_text(f'''import QtQuick
import "{module}" as Prod
Rectangle {{width:640;height:450;color:"#8f8f8f"
Prod.SoftShadow {{target:card;blur:30;offsetY:8;color:Qt.rgba(0,0,0,.5)}}
Rectangle {{id:card;x:100;y:50;width:440;height:320;radius:12;color:"white"}}
}}''')
    view = QQuickView()
    view.setSource(QUrl.fromLocalFile(str(qml)))
    view.show()
    try:
        QTest.qWait(600)
        shot = view.grabWindow()
        assert shot.pixelColor(320,408).red() < 143
        assert shot.pixelColor(320,440).red() == 143
        assert shot.pixelColor(320,200).name() == '#ffffff'
    finally:
        view.close()
