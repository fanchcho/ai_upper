# 中文维护说明：实现 targeted 对应的产品渲染或验证职责；边界见下方模块说明。
import os,subprocess,time,json
from pathlib import Path
R=Path.cwd();O=R/'docs/audit/avatar-8e3ea9f';e=os.environ|{'AI_UPPER_HOME':'/tmp/ai-upper-avatar/.tmp/target-home','TMPDIR':str(R/'.tmp/avatar-8e3ea9f'),'QT_QPA_PLATFORM':'offscreen','LD_LIBRARY_PATH':str(R/'.tmp/wm/usr/lib/aarch64-linux-gnu')};cmd=[str(R/'.venv/bin/python'),'-m','pytest','app/tests/test_avatar_render.py','app/tests/test_humation_runtime.py','app/tests/test_qml_quick_start_wrap.py','-q','--tb=short'];start=time.monotonic()
with (O/'targeted.log').open('w') as f:r=subprocess.run(cmd,env=e,stdout=f,stderr=subprocess.STDOUT)
(O/'targeted-result.json').write_text(json.dumps({'head':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),'command':cmd,'exit_code':r.returncode,'wall_seconds':time.monotonic()-start,'AI_UPPER_HOME':e['AI_UPPER_HOME']},indent=2));print((O/'targeted.log').read_text())
