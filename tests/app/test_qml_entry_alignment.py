"""原版入口集合：额外入口不再创建，底层服务单独保留。"""
from test_qml_settings_provider import qapp as qapp, _build_window, _pump
from PySide6.QtCore import QObject


def test_reference_entry_set(qapp, tmp_path, monkeypatch):
    w,b,s,v,t,e = _build_window(tmp_path, monkeypatch, 'chat')
    try:
        assert w.findChild(QObject, 'chatManagePersonas') is None
        assert w.findChild(QObject, 'railRoster') is not None
        w.setProperty('page', 'settings-extensions'); _pump(qapp,.3)
        assert w.findChild(QObject, 'extensionsManageMcp') is None
        assert w.findChild(QObject, 'extensionsImportSkill') is None
    finally:
        t.stop(); w.close(); e.deleteLater(); _pump(qapp,.1)
