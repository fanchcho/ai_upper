# 中文维护说明：验证 test_qml_general_segment_color 的既定行为；断言与产品语义一同维护。
"""Selected general-setting segments follow deva redesign.css --bg-elevated."""
from test_qml_window_controls import qapp as qapp, _build_window, _find_item, _pump


def test_general_selected_segment_uses_elevated_surface(qapp, tmp_path, monkeypatch):
    window, bridge, ticker, engine = _build_window(tmp_path, monkeypatch)
    try:
        window.setProperty('page', 'settings-general')
        _pump(qapp)
        choice = _find_item(window.contentItem(), 'settingsThemeChoice')
        def walk(item):
            yield item
            for child in item.childItems():
                yield from walk(child)
        for theme, expected in [('dark', '#2a2a2e'), ('light', '#ffffff')]:
            bridge.setTheme(theme)
            _pump(qapp, .1)
            selected = next(item for item in walk(choice)
                            if item.property('modelData') == theme.title())
            assert selected.property('color').name() == expected
    finally:
        ticker.stop()
        window.close()
        engine.deleteLater()
