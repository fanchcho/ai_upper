# 中文维护说明：实现 experiments 对应的产品渲染或验证职责；边界见下方模块说明。
from pathlib import Path
import subprocess,os,json
R=Path.cwd();O=R/'docs/audit/recheck-a2d6365'
env=os.environ|{'AI_UPPER_HOME':'/tmp/ai-upper-recheck/.tmp/experiment','QT_QPA_PLATFORM':'offscreen','QT_QUICK_BACKEND':'software','LD_LIBRARY_PATH':str(R/'.tmp/wm/usr/lib/aarch64-linux-gnu'),'TMPDIR':str(R/'.tmp/recheck-a2d6365'),'FONTCONFIG_FILE':str(R/'.tmp/recheck-a2d6365/fonts.conf')}
results=[]
for n in ['row-experiment','table-box-experiment','outer-border-experiment']:
 cmd=[str(R/'.venv/bin/python'),'.tmp/body-6277a2e490/'+n+'.py'];r=subprocess.run(cmd,env=env,text=True,capture_output=True);(O/(n+'.json')).write_text(r.stdout);(O/(n+'.stderr')).write_text(r.stderr);results.append({'command':cmd,'exit':r.returncode})
(O/'experiment-commands.json').write_text(json.dumps(results,indent=2));print(results)
s=(R/'.tmp/close-b2b1844e6d/menu-b2e253a.py').read_text().replace('close-b2b1844e6d','recheck-a2d6365').replace('menu-b2e253a','menu-a2d6365');(R/'.tmp/recheck-a2d6365/menu.py').write_text(s)
r=subprocess.run([str(R/'.venv/bin/python'),'.tmp/recheck-a2d6365/menu.py'],env=env,text=True,capture_output=True);(O/'menu.log').write_text(r.stdout+r.stderr)
