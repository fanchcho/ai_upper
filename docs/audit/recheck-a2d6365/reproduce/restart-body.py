# 中文维护说明：实现 restart-body 对应的产品渲染或验证职责；边界见下方模块说明。
import subprocess,os,json,signal,time,resource,shutil
from pathlib import Path
R=Path.cwd();O=R/'docs/audit/recheck-a2d6365';p=json.loads((O/'processes.json').read_text());os.kill(p['electron'],signal.SIGTERM);time.sleep(2)
if Path('core').exists():Path('core').rename(R/'.tmp/recheck-a2d6365/core-reference-exit')
e=os.environ|{'DISPLAY':':186','DEVA_HOME':'/tmp/ai-upper-recheck/.tmp/reference','AI_UPPER_HOME':'/tmp/ai-upper-recheck/.tmp/home','TMPDIR':str(R/'.tmp/recheck-a2d6365'),'FONTCONFIG_FILE':str(R/'.tmp/recheck-a2d6365/fonts.conf'),'LD_LIBRARY_PATH':':'.join(str(R/x) for x in ['.tmp/wm/usr/lib/aarch64-linux-gnu','.tmp/extensions-complete/runtime/usr/lib/aarch64-linux-gnu'])}
shutil.copytree('/tmp/ai-upper-close-b2b1844e6d/.tmp/fixture/data','/tmp/ai-upper-recheck/.tmp/reference/data',dirs_exist_ok=True)
resource.setrlimit(resource.RLIMIT_CORE,(0,0))
r=subprocess.Popen([str(R/'.tmp/extensions-complete/browser/node_modules/electron/dist/electron'),'--no-sandbox','--disable-gpu','--remote-debugging-port=9347','--user-data-dir='+str(R/'.tmp/recheck-a2d6365/profile'),'/home/agent/shared_workspace/deva/apps/desktop/out/main/index.js'],env=e,stdout=(O/'electron-restart-body.log').open('w'),stderr=subprocess.STDOUT,start_new_session=True);p['electron']=r.pid;(O/'processes.json').write_text(json.dumps(p));time.sleep(3)
with (O/'body-reference.log').open('w') as f:subprocess.run(['node','.tmp/recheck-a2d6365/body-reference.mjs'],stdout=f,stderr=subprocess.STDOUT,check=True)
