# 中文维护说明：实现 electron 对应的产品渲染或验证职责；边界见下方模块说明。
import os,subprocess,pathlib,json,time
R=pathlib.Path.cwd();O=R/'docs/audit/recheck-a2d6365';T=pathlib.Path('/tmp/ai-upper-close-b2b1844e6d/.tmp');env=os.environ.copy();env.update(FONTCONFIG_FILE=str(R/'.tmp/close-b2b1844e6d/fonts.conf'),DISPLAY=':186',DEVA_HOME='/tmp/ai-upper-recheck/.tmp/reference',AI_UPPER_HOME=str(T/'home'),TMPDIR=str(R/'.tmp/close-b2b1844e6d'),LD_LIBRARY_PATH=':'.join(str(R/p) for p in ['.tmp/wm/usr/lib/aarch64-linux-gnu','.tmp/extensions-complete/runtime/usr/lib/aarch64-linux-gnu']),PATH=str(R/'.tmp/wm/usr/bin')+':'+env['PATH'])
x=subprocess.Popen([str(R/'.tmp/wm/usr/bin/Xvfb'),':186','-screen','0','1400x900x24','-ac'],env=env,stdout=(O/'xvfb.log').open('w'),stderr=subprocess.STDOUT);time.sleep(2)
p=subprocess.Popen([str(R/'.tmp/extensions-complete/browser/node_modules/electron/dist/electron'),'--no-sandbox','--disable-gpu','--remote-debugging-port=9347','--user-data-dir='+str(R/'.tmp/recheck-a2d6365/profile'),'/home/agent/shared_workspace/deva/apps/desktop/out/main/index.js'],env=env,stdout=(O/'electron.log').open('w'),stderr=subprocess.STDOUT)
(O/'processes.json').write_text(json.dumps({'xvfb':x.pid,'electron':p.pid}));print(x.pid,p.pid)

print('EXIT',p.wait(),flush=True)
