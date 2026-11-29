"""测试专用字体输入：验证资产哈希、实际加载族和正文栈；不进入发行源码。"""
import hashlib
import json
from pathlib import Path
import sys

_loaded = False


def backend_metrics():
    """已审核的 Qt 6.11 后端精确参考；未知平台必须失败。"""
    path = Path(__file__).with_name('fixtures') / 'font_backend_metrics.json'
    return json.loads(path.read_text(encoding='utf-8'))[sys.platform]


def install():
    """显式加载固定文件；回退到系统字体必须报错而不能跳过。"""
    global _loaded
    from PySide6.QtGui import QFont, QFontDatabase, QFontInfo
    from markdown import document
    if not _loaded:
        root = Path(__file__).with_name('fixtures') / 'fonts'
        for entry in json.loads((root / 'manifest.json').read_text(encoding='utf-8')):
            path = root / entry['file']
            assert hashlib.sha256(path.read_bytes()).hexdigest() == entry['sha256'], str(path)
            handle = QFontDatabase.addApplicationFont(str(path))
            assert handle >= 0, 'pinned font load failed: ' + str(path)
            assert entry['family'] in QFontDatabase.applicationFontFamilies(handle)
        for family in ('DejaVu Sans', 'DejaVu Sans Mono', 'Noto Sans CJK SC'):
            assert QFontInfo(QFont(family)).family() == family, 'pinned font fallback: ' + family
        _loaded = True
    document.SANS_STACK = ('DejaVu Sans', 'Noto Sans CJK SC')
    document.MONO_STACK = ('DejaVu Sans Mono',)
    # dataclass 构造器在定义时捕获默认值，必须同时注入测试默认参数。
    document.BodyStyle.__init__.__defaults__ = (1.0, False, document.SANS_STACK, document.MONO_STACK)
    assert document.BodyStyle().sans == document.SANS_STACK
    assert document.BodyStyle().mono == document.MONO_STACK
    document._invalidate_font_caches()
