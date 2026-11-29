# 中文维护说明：实现 before 对应的产品渲染或验证职责；边界见下方模块说明。
from pathlib import Path
import subprocess
O=Path('docs/audit/last-70ab144');paths=[Path('app/src/qml/Main.qml'),Path('app/src/qml_shell.py')];saved={p:p.read_bytes() for p in paths}
for p in O.glob('qml-70ab14488b-*'):p.rename(p.with_name(p.name.replace('qml-70ab14488b','qml-working')))
try:
 for p in paths:p.write_bytes(subprocess.check_output(['git','show','HEAD:'+str(p)]))
 subprocess.run(['python','.tmp/last-70ab144/shots.py'],check=True)
finally:
 for p,data in saved.items():p.write_bytes(data)
