# 中文维护说明：验证 test_qml_quick_start_wrap 的既定行为；断言与产品语义一同维护。
"""QuickStart follows CSS flex line centring and per-line stretch."""
from test_qml_settings_overlay import qapp as qapp
from test_qml_context_menu import _build_window, _find_item, _pump


def test_seven_cards_center_each_line_and_stretch_only_that_line(qapp, tmp_path, monkeypatch):
    window, bridge, store, home, ticker, engine = _build_window(tmp_path, monkeypatch)
    try:
        ticker.stop()
        window.setProperty('page', 'chat')
        window.setProperty('sessions', [])
        names = ['analyst', 'designer', 'Deva', 'reviewer', 'tester', 'writer', '小码酱']
        window.setProperty('quickStartPersonas', [
            {'id': str(i), 'name': name, 'desc': 'Persona'} for i, name in enumerate(names)
        ])
        _pump(qapp, .4)
        from PySide6.QtCore import QPointF
        for i in range(7):
            card = _find_item(window.contentItem(), 'quickStartCard_' + str(i))
            p = card.mapToScene(QPointF(0, 0))
            assert card.width() == 130
            assert card.height() == (146 if i < 5 else 150)
            assert p.x() == ([461, 607, 753, 899, 1045, 680, 826][i])
            assert p.y() == (313.75 if i < 5 else 475.75)
    finally:
        ticker.stop()
        window.close()
        engine.deleteLater()
