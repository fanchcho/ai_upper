# 中文维护说明：实现 lcd 对应的产品渲染或验证职责；边界见下方模块说明。
from pathlib import Path
import os,subprocess,shutil,time,json,resource
R=Path.cwd();O=R/'docs/audit/physical-2c3eb4b';home=Path('/tmp/ai-upper-recheck/.tmp/four-body');home.mkdir(exist_ok=True);(home/'personas').mkdir(exist_ok=True)
T=Path('/tmp/ai-upper-close-b2b1844e6d/.tmp/seed-dark')
shutil.copyfile(T/'config.json',home/'config.json')
for n in [f.name for f in (T/'personas').glob('*.md')]:shutil.copyfile(T/'personas'/n,home/'personas'/n)
shutil.copytree('/tmp/ai-upper-close-b2b1844e6d/.tmp/fixture/data',home/'data',dirs_exist_ok=True)
env=os.environ|{'DISPLAY':':188','DEVA_HOME':str(home),'AI_UPPER_HOME':'/tmp/ai-upper-recheck/.tmp/avatar-home','TMPDIR':str(R/'.tmp/physical-2c3eb4b'),'FONTCONFIG_FILE':str(R/'.tmp/physical-2c3eb4b/fonts.conf'),'LD_LIBRARY_PATH':':'.join(str(R/x) for x in ['.tmp/wm/usr/lib/aarch64-linux-gnu','.tmp/extensions-complete/runtime/usr/lib/aarch64-linux-gnu'])}
x=subprocess.Popen([str(R/'.tmp/wm/usr/bin/Xvfb'),':188','-screen','0','1400x900x24','-ac'],env=env);time.sleep(2)
resource.setrlimit(resource.RLIMIT_CORE,(0,0))
p=subprocess.Popen([str(R/'.tmp/extensions-complete/browser/node_modules/electron/dist/electron'),'--no-sandbox','--disable-gpu',*(['--disable-prefer-compositing-to-lcd-text'] if os.environ.get('LCD_VARIANT')=='disabled' else ['--enable-prefer-compositing-to-lcd-text'] if os.environ.get('LCD_VARIANT')=='enabled' else []),'--remote-debugging-port=9351','--user-data-dir='+str(R/'.tmp/physical-2c3eb4b/two-profile'),'/home/agent/shared_workspace/deva/apps/desktop/out/main/index.js'],env=env,stdout=(O/('lcd-'+os.environ['LCD_VARIANT']+'-'+os.environ['AUDIT_DPI']+'.log')).open('w'),stderr=subprocess.STDOUT)
time.sleep(3)
try:
 with (O/('lcd-capture-'+os.environ['LCD_VARIANT']+'-'+os.environ['AUDIT_DPI']+'.log')).open('w') as f:subprocess.run(['node',str(R/'.tmp/physical-2c3eb4b/lcd.mjs')],stdout=f,stderr=subprocess.STDOUT,check=True)
finally:p.terminate();p.wait(timeout=10);x.terminate()
