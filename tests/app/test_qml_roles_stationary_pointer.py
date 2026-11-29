# 中文维护说明：验证 test_qml_roles_stationary_pointer 的既定行为；断言与产品语义一同维护。
"""Menu scrolling must not turn a stationary pointer into a new hover selection."""
from test_qml_settings_provider import qapp as qapp, _build_window, _pump, _click
from PySide6.QtCore import QObject, Qt, QPoint
from PySide6.QtTest import QTest


def test_end_survives_scroll_under_stationary_pointer(qapp, tmp_path, monkeypatch):
    w,b,s,v,t,e = _build_window(tmp_path, monkeypatch, 'chat')
    try:
        from mvvm.services.plugin_identity import shared_store
        for i in range(7):
            shared_store().upsert({'name': 'Role '+str(i), 'prompt': 'test'})
        p=s.home/'skills/alpha';p.mkdir(parents=True)
        (p/'SKILL.md').write_text('---\nname: alpha\n---\nInstructions\n')
        w.setProperty('page','settings-extensions');_pump(qapp,.5)
        QTest.mouseClick(w,Qt.LeftButton,Qt.NoModifier,QPoint(580,397));_pump(qapp,.3)
        trigger=w.findChild(QObject,'extensionRolesTrigger')
        _click(w,trigger);_pump(qapp,.3)
        popup=next(o for o in w.findChildren(QObject,'extensionRolesPopup') if o.property('opened'))
        scroll = popup.property('contentItem')
        assert scroll.property('contentY') == 0
        # CSS overflow includes the 6px padding; only the 1px border is outside.
        assert scroll.property('height') == popup.property('height') - 2
        content = next(o for o in scroll.childItems()[0].childItems() if o.property('focus'))
        assert content.property('y') == 6
        assert content.property('width') == popup.property('width') - 16
        assert scroll.property('contentHeight') == content.property('height') + 12
        QTest.mouseMove(w,QPoint(600,490));_pump(qapp,.2)
        for key,row in [(Qt.Key_Home,0),(Qt.Key_Down,1),(Qt.Key_Up,0),(Qt.Key_End,7),(Qt.Key_Home,0)]:
            QTest.keyClick(w,key);_pump(qapp,.3)
            assert popup.property('activeRow') == row
    finally:
        t.stop();w.close();e.deleteLater();_pump(qapp,.1)
