# 中文维护说明：验证 test_qml_skill_preview_height 的既定行为；断言与产品语义一同维护。
"""Skill previews size to content, bounded by the remaining detail viewport."""
from test_qml_settings_provider import qapp as qapp, _build_window, _pump, _find_item, _click


def test_skill_preview_short_content_does_not_fill_viewport(qapp, tmp_path, monkeypatch):
    window, bridge, settings, vault, ticker, engine = _build_window(tmp_path, monkeypatch, 'chat')
    try:
        skill = settings.home / 'skills' / 'audit-height'
        skill.mkdir(parents=True)
        (skill / 'SKILL.md').write_text('---\nname: audit-height\n---\nShort instructions.\n')
        window.setProperty('page', 'settings-extensions')
        _pump(qapp)
        def walk(item):
            yield item
            for child in item.childItems():
                yield from walk(child)
        label = next(item for item in walk(window.contentItem())
                     if item.property('text') == 'audit-height')
        _click(window, label)
        _pump(qapp)
        scroll = _find_item(window.contentItem(), 'extensionInstructionsScroll')
        assert scroll is not None
        assert 64 <= scroll.parentItem().height() < 100
    finally:
        ticker.stop()
        window.close()
        engine.deleteLater()
