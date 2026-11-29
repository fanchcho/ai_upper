"""Selected general-setting segments follow deva redesign.css --bg-elevated."""
from test_qml_window_controls import qapp, _build_window, _find_item, _pump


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


def test_general_rows_follow_reference_box_sizes(qapp, tmp_path, monkeypatch):
    window, bridge, ticker, engine = _build_window(tmp_path, monkeypatch)
    try:
        window.setProperty('page', 'settings-general')
        _pump(qapp)
        language = _find_item(window.contentItem(), 'settingsLanguageChoice')
        theme = _find_item(window.contentItem(), 'settingsThemeChoice')
        # .cf-set__row: 30px segment + 12px top/bottom padding;
        # following rows additionally own a 1px top border.
        assert language.height() == 54
        assert theme.height() == 55
        assert language.parentItem().height() == 164
    finally:
        ticker.stop()
        window.close()
        engine.deleteLater()
