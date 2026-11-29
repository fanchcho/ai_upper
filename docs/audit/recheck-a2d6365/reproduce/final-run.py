# 中文维护说明：实现 final-run 对应的产品渲染或验证职责；边界见下方模块说明。
from pathlib import Path
import subprocess,os,json,time
R=Path.cwd();O=R/'docs/audit/recheck-a2d6365';F=R/'docs/audit/recheck-262c35fde1';F.mkdir(exist_ok=True)
# The first full run was already collected before the About fix; retain it as diagnostic evidence.
while not (O/'pytest-result.json').exists():time.sleep(2)
s=(R/'.tmp/recheck-a2d6365/full.py').read_text().replace("O=R/'docs/audit/recheck-a2d6365'","O=R/'docs/audit/recheck-262c35fde1'").replace('/full-pytest','/final-pytest').replace('/full-home','/final-home')
(R/'.tmp/recheck-a2d6365/final-full.py').write_text(s)
exec(compile(s,'final-full','exec'))
