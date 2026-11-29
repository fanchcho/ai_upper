# 中文维护说明：实现 verify-chunk-fix 对应的产品渲染或验证职责；边界见下方模块说明。
import sys,inspect,textwrap
from pathlib import Path
sys.path.insert(0,str(Path('app/src').resolve()))
import markdown.document as module
source=textwrap.dedent(inspect.getsource(module._Renderer._table))
source=source.replace('if self._has_content else 0.0','if self._has_content or cursor.position() == 0 else 0.0')
ns={};exec(source,vars(module),ns);module._Renderer._table=ns['_table']
import pytest
raise SystemExit(pytest.main(['-q','app/tests/test_markdown_chunked.py','app/tests/test_markdown_geometry_parity.py','--tb=short']))
