# 中文维护说明：回归验证 — Bootstrap remains usable before the app and its catalogue can be imported.
"""Bootstrap remains usable before the app and its catalogue can be imported."""
import importlib.util
import json
from pathlib import Path
import sys

from locale_runtime import catalogues, selected_locale


def loader():
    path=Path(__file__).resolve().parents[2] / 'tools/appbuild/egg_loader.py'
    spec=importlib.util.spec_from_file_location('isolated_egg_loader',path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_boot_errors_are_available_without_the_product_catalogue():
    """模板 bootstrap 独立于应用语言包，在应用解密前提供可读的错误。"""
    module = loader()
    for key, expected in [('invalid', 'egg key must be a hexadecimal string'),
                          ('ff', 'egg key must contain at least 16 bytes')]:
        try:
            module._key_bytes(key)
        except ValueError as exc:
            assert str(exc) == expected
        else:
            assert False
    assert module._key_bytes('00' * 16) == bytes(16)


def test_boot_precedence_and_errors(tmp_path, monkeypatch):
    """产品语言选择仍完整测试；构建器 bootstrap 错误按模板保持稳定英文。"""
    module = loader()
    monkeypatch.setenv('AI_UPPER_HOME', str(tmp_path))
    monkeypatch.delenv('AI_UPPER_LANG', raising=False)
    monkeypatch.setenv('LC_ALL', 'zh_CN.UTF-8')
    for config, env, argv, expected in [(None,None,[], 'zh-CN'),('en',None,[],'en'),('en','zh-CN',[],'zh-CN'),('zh-CN','zh-CN',['--lang','en'],'en')]:
        if config:
            (tmp_path/'config.json').write_text(json.dumps({'locale':config}), encoding='utf-8')
        if env:
            monkeypatch.setenv('AI_UPPER_LANG',env)
        monkeypatch.setattr(sys,'argv',['app']+argv)
        assert selected_locale() == expected
        try:
            module._key_bytes('not-a-key')
        except ValueError as exc:
            assert str(exc) == 'egg key must be a hexadecimal string'
        else:
            assert False
