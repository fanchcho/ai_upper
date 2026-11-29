# 中文维护说明：实现 two-final 对应的产品渲染或验证职责；边界见下方模块说明。
from pathlib import Path
import os,subprocess,shutil,time,json,resource
R=Path.cwd();O=R/'docs/audit/recheck-a2d6365';home=Path('/tmp/ai-upper-recheck/.tmp/two-final');home.mkdir(exist_ok=True);(home/'personas').mkdir(exist_ok=True)
T=Path('/tmp/ai-upper-close-b2b1844e6d/.tmp/seed-dark')
shutil.copyfile(T/'config.json',home/'config.json')
for n in ['general.md','xiaomajiang.md']:shutil.copyfile(T/'personas'/n,home/'personas'/n)
env=os.environ|{'DISPLAY':':186','DEVA_HOME':str(home),'AI_UPPER_HOME':'/tmp/ai-upper-recheck/.tmp/two-home','TMPDIR':str(R/'.tmp/recheck-a2d6365'),'FONTCONFIG_FILE':str(R/'.tmp/recheck-a2d6365/fonts.conf'),'LD_LIBRARY_PATH':':'.join(str(R/x) for x in ['.tmp/wm/usr/lib/aarch64-linux-gnu','.tmp/extensions-complete/runtime/usr/lib/aarch64-linux-gnu'])}
resource.setrlimit(resource.RLIMIT_CORE,(0,0))
p=subprocess.Popen([str(R/'.tmp/extensions-complete/browser/node_modules/electron/dist/electron'),'--no-sandbox','--disable-gpu','--remote-debugging-port=9349','--user-data-dir='+str(R/'.tmp/recheck-a2d6365/two-profile'),'/home/agent/shared_workspace/deva/apps/desktop/out/main/index.js'],env=env,stdout=(O/'two-electron.log').open('w'),stderr=subprocess.STDOUT)
time.sleep(3)
s=(R/'.tmp/recheck-a2d6365/body-quick-reference.mjs').read_text().replace('9347','9349').replace('quick-seven','quick-two');dest=R/'.tmp/recheck-a2d6365/two-reference.mjs';dest.write_text(s)
try:
 with (O/'two-final.log').open('w') as f:subprocess.run(['node',str(dest)],stdout=f,stderr=subprocess.STDOUT,check=True)
finally:p.terminate();p.wait(timeout=10)
