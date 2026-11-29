# 中文维护说明：验证 test_qml_settings_corners 的既定行为；断言与产品语义一同维护。
"""Child pane fills must preserve the settings modal's rounded lower corners."""
from PySide6.QtCore import QPoint, Qt
from PySide6.QtTest import QTest
from test_qml_settings_provider import qapp as qapp, _build_window, _pump


def test_modal_children_preserve_lower_corners(qapp, tmp_path, monkeypatch):
    w,b,s,v,t,e = _build_window(tmp_path, monkeypatch, 'settings-general')
    try:
        _pump(qapp,.3)
        shot = w.grabWindow()
        assert shot.pixelColor(281,688) != shot.pixelColor(281,670)
        p=s.home/'skills/alpha';p.mkdir(parents=True)
        (p/'SKILL.md').write_text('---\nname: alpha\n---\nInstructions\n')
        w.setProperty('page','settings-extensions');_pump(qapp,.4)
        QTest.mouseClick(w,Qt.LeftButton,Qt.NoModifier,QPoint(580,397));_pump(qapp,.3)
        shot = w.grabWindow()
        assert shot.pixelColor(998,688) != shot.pixelColor(998,670)
    finally:
        t.stop();w.close();e.deleteLater();_pump(qapp,.1)
