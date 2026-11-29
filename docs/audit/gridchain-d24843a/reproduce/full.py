# 中文维护说明：实现 full 对应的产品渲染或验证职责；边界见下方模块说明。
import time,subprocess,pathlib,os,json
R=pathlib.Path.cwd();O=R/'docs/audit/gridchain-d24843a'
e=os.environ.copy();e.update(AI_UPPER_HOME='/tmp/ai-upper-production/.tmp/full-home',TMPDIR=str(R/'.tmp/gridchain-d24843a'),LD_LIBRARY_PATH=str(R/'.tmp/wm/usr/lib/aarch64-linux-gnu'),QT_QPA_PLATFORM='offscreen',PATH=str(R/'.venv/bin')+':'+e['PATH'])
Path = pathlib.Path
Path('/tmp/ai-upper-production/.tmp').mkdir(parents=True, exist_ok=True)
cmd=[str(R/'.venv/bin/python'),'-m','pytest','-q','--tb=short','--basetemp=/tmp/ai-upper-production/.tmp/full-pytest','--junitxml='+str(O/'pytest.xml')];head=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip();(O/'test-command.json').write_text(json.dumps({'head':head,'command':cmd,'environment':{k:e[k] for k in ['AI_UPPER_HOME','TMPDIR','LD_LIBRARY_PATH','QT_QPA_PLATFORM']}},indent=2));start=time.monotonic()
with (O/'pytest-full.log').open('w') as f:r=subprocess.run(cmd,env=e,stdout=f,stderr=subprocess.STDOUT)
(O/'pytest-result.json').write_text(json.dumps({'head':head,'exit_code':r.returncode,'wall_seconds':time.monotonic()-start},indent=2))

import xml.etree.ElementTree as ET
suites = ET.parse(O/'pytest.xml').getroot().findall('testsuite')
result = json.loads((O/'pytest-result.json').read_text())
result.update(tests=sum(int(s.get('tests')) for s in suites), failed=sum(int(s.get('failures')) for s in suites), errors=sum(int(s.get('errors')) for s in suites), skipped=sum(int(s.get('skipped')) for s in suites), junit_seconds=sum(float(s.get('time')) for s in suites))
import re
result['pytest_summary_seconds']=float(re.search(r'in ([0-9.]+)s', (O/'pytest-full.log').read_text().splitlines()[-1])[1])
result['passed']=result['tests']-result['failed']-result['errors']-result['skipped']
(O/'pytest-result.json').write_text(json.dumps(result,indent=2));print(json.dumps(result))
