# 中文维护说明：实现 final-full 对应的产品渲染或验证职责；边界见下方模块说明。
import time,subprocess,pathlib,os,json
R=pathlib.Path.cwd();O=R/'docs/audit/recheck-262c35fde1'
e=os.environ.copy();e.update(AI_UPPER_HOME='/tmp/ai-upper-recheck/.tmp/final-home',TMPDIR=str(R/'.tmp/recheck-a2d6365'),LD_LIBRARY_PATH=str(R/'.tmp/wm/usr/lib/aarch64-linux-gnu'),QT_QPA_PLATFORM='offscreen',PATH=str(R/'.venv/bin')+':'+e['PATH'])
cmd=[str(R/'.venv/bin/python'),'-m','pytest','-q','--tb=short','--basetemp=/tmp/ai-upper-recheck/.tmp/final-pytest','--junitxml='+str(O/'pytest.xml')];head=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip();(O/'test-command.json').write_text(json.dumps({'head':head,'command':cmd,'environment':{k:e[k] for k in ['AI_UPPER_HOME','TMPDIR','LD_LIBRARY_PATH','QT_QPA_PLATFORM']}},indent=2));start=time.monotonic()
with (O/'pytest-full.log').open('w') as f:r=subprocess.run(cmd,env=e,stdout=f,stderr=subprocess.STDOUT)
(O/'pytest-result.json').write_text(json.dumps({'head':head,'exit_code':r.returncode,'wall_seconds':time.monotonic()-start},indent=2))
