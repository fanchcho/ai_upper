#!/usr/bin/env python
# -*- encoding: utf-8 -*-
'''
@文件    :conftest.py
@时间    :2026/11/29 01:13:11
@作者    :FCC
@版本    :1.0
@邮箱    :fanchcho@gmail.com
@说明    :共享仓库路径；不读取构建配置，应用源码固定为根 app/src。
'''

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
for path in (ROOT, ROOT / "tools", ROOT / "app" / "src"):
    sys.path.insert(0, str(path))

import pytest
sys.path.insert(0, str(ROOT / "tests" / "app"))


@pytest.fixture(autouse=True)
def _flush_qt_deferred_deletes():
    """Run ``deleteLater()`` while Qt is still alive.

    QML tests close their window and call ``engine.deleteLater()`` in a
    ``finally`` block, but pytest has no event loop between tests. The
    deferred C++ delete then executes during interpreter shutdown, after the
    QApplication has been destroyed, and Qt segfaults with no Python frame.
    Flushing here keeps the object lifetime inside the application lifetime.

    Only touch Qt when it is already loaded, so tests that assert the binding
    shim does not import Qt keep an untouched environment.
    """
    yield
    if "PySide6.QtCore" not in sys.modules:
        return
    from PySide6.QtCore import QCoreApplication, QEvent

    QCoreApplication.sendPostedEvents(None, QEvent.DeferredDelete)


@pytest.fixture(autouse=True)
def _legacy_text_language(request, monkeypatch):
    """Existing application scenarios assert their original Chinese UI strings.

    Build/CLI tests retain the English host default. Dedicated i18n tests set
    their own locale and verify both languages and selection precedence.
    """
    name = request.node.fspath.basename
    chinese = ('test_qml_chat_files.py', 'test_settings_write.py', 'test_compaction.py', 'test_host_write.py', 'test_provider_headers.py', 'test_chat_vm_compaction.py', 'test_chat_vm_todos.py', 'test_chat_streaming.py', 'test_mvvm_example.py', 'test_chat_vm.py', 'test_chat_sessions_vm.py', 'test_transcript_render.py',
               'test_deva_panes.py', 'test_settings_vm.py', 'test_provider_gateway.py',
               'test_provider_setup.py', 'test_demo.py', 'test_mvvm.py')
    if name in chinese:
        monkeypatch.setenv('AI_UPPER_LANG', 'zh-CN')


@pytest.fixture(scope="session", autouse=True)
def _qt_application_lifetime():
    """Destroy native Qt state before Python tears down binding callbacks."""
    yield
    if "PySide6.QtCore" not in sys.modules:
        return
    from PySide6.QtCore import QCoreApplication, QEvent
    import shiboken6

    app = QCoreApplication.instance()
    if app is not None:
        from PySide6.QtGui import QGuiApplication
        if isinstance(app, QGuiApplication):
            # The offscreen clipboard owns test-created QMimeData. Its static
            # destructor runs after Python; release binding callbacks now.
            app.clipboard().clear()
        QCoreApplication.sendPostedEvents(None, QEvent.DeferredDelete)
        shiboken6.delete(app)


@pytest.fixture(autouse=True)
def _restore_product_environment():
    """隔离直接写入 os.environ 的 QML 夹具，避免语言及数据目录泄漏到下一用例。"""
    import os
    names = ("AI_UPPER_HOME", "AI_UPPER_LANG", "DEVA_ASSETS_DIR", "DEVA_SECRETS_BACKEND")
    previous = {name: os.environ.get(name) for name in names}
    yield
    for name, value in previous.items():
        if value is None:
            os.environ.pop(name, None)
        else:
            os.environ[name] = value


@pytest.fixture(autouse=True)
def _pinned_reference_fonts(request):
    """仅真实 QML 用例固定测试字体；无 Qt 的构建器测试不导入 GUI。"""
    if "qapp" in request.fixturenames:
        request.getfixturevalue("qapp")
        from markdown import document
        from pinned_fonts import install
        previous = (document.SANS_STACK, document.MONO_STACK, document.BodyStyle.__init__.__defaults__)
        # 字体栈语义测试必须验证产品默认值；几何测试才注入参考栈。
        if request.node.fspath.basename != "test_markdown_document.py":
            install()
        yield
        document.SANS_STACK, document.MONO_STACK, document.BodyStyle.__init__.__defaults__ = previous
        document._invalidate_font_caches()
    else:
        yield
