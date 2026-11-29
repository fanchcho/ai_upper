# 中文维护说明：实现 reproduce-geometry 对应的产品渲染或验证职责；边界见下方模块说明。
import importlib.util, sys
from pathlib import Path
sys.path.insert(0,str(Path('app/src').resolve()))
import markdown.document as current
spec=importlib.util.spec_from_file_location('before_document','.tmp/body-6277a2e490/before-document.py');old=importlib.util.module_from_spec(spec);sys.modules[spec.name]=old;spec.loader.exec_module(old)
current._Renderer._rule=old._Renderer._rule
current._Renderer._table=old._Renderer._table
import pytest
raise SystemExit(pytest.main(['-q','app/tests/test_markdown_geometry_parity.py','--tb=short']))
