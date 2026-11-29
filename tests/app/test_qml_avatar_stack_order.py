# 中文维护说明：验证 test_qml_avatar_stack_order 的既定行为；断言与产品语义一同维护。
"""Role summaries use roster order regardless of the order roles were selected."""
import json
from PySide6.QtCore import QObject, QPoint, Qt
from PySide6.QtTest import QTest
from test_qml_settings_provider import qapp, _build_window, _pump


def test_role_stack_and_summary_follow_roster(qapp, tmp_path, monkeypatch):
    w,b,s,v,t,e = _build_window(tmp_path, monkeypatch, 'chat')
    try:
        from mvvm.services.plugin_identity import shared_store
        from mvvm.services.extension_settings import ExtensionSettings
        store = shared_store()
        records = [store.upsert({'name': name, 'prompt': 'test'}) for name in ['Zulu', 'Alpha', 'Bravo', 'Delta', 'Echo']]
        roles = [p['id'] for p in records]
        p=s.home/'skills/alpha';p.mkdir(parents=True)
        (p/'SKILL.md').write_text('---\nname: alpha\n---\nInstructions\n')
        ExtensionSettings(s,v).update('skill','alpha',{'roles': roles})
        expected = [p['id'] for p in store.list_personas() if p['id'] in roles]
        assert expected != roles
        row = next(r for r in b.extensionRows() if r['id']=='alpha')
        assert row['pickedRoles'] == expected
        w.setProperty('page','settings-extensions');_pump(qapp,.4)
        QTest.mouseClick(w,Qt.LeftButton,Qt.NoModifier,QPoint(580,397));_pump(qapp,.3)
        detail = next(o for o in w.findChildren(QObject) if o.property('pickedRoles') is not None)
        assert detail.property('pickedRoles').toVariant() == expected
        assert detail.rolesSummary() == 'Alpha, Bravo and 3 more'
    finally:
        t.stop();w.close();e.deleteLater();_pump(qapp,.1)


def test_role_menu_collation_and_manual_order(qapp, tmp_path, monkeypatch):
    w,b,s,v,t,e = _build_window(tmp_path, monkeypatch, 'chat')
    try:
        from mvvm.services.plugin_identity import shared_store
        records = [shared_store().upsert({'name': name, 'prompt': 'test'})
                   for name in ['Deva', 'analyst', 'designer']]
        assert [p['name'] for p in b._extension_personas()] == ['analyst', 'designer', 'Deva']
        s.set_config({'personas': {'order': [records[0]['id']]}})
        assert [p['name'] for p in b._extension_personas()] == ['Deva', 'analyst', 'designer']
    finally:
        t.stop();w.close();e.deleteLater();_pump(qapp,.1)
