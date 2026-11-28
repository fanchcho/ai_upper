# 中文维护说明：模块职责 — run2
import os,subprocess,json
from pathlib import Path
out=[]
for i in range(1,4):
 for mode in ['control2','idle2','input2']:
  env=dict(os.environ,AI_UPPER_HOME=f'/tmp/ai-upper-idle-{mode}-{i}',LD_LIBRARY_PATH=str(Path.cwd()/'.tmp/wm/usr/lib/aarch64-linux-gnu'),PYTHONDONTWRITEBYTECODE='1',PROBE_INPUT='1' if mode=='input2' else '0')
  name=f'.tmp/idle-prefetch/{mode}-{i}'
  with open(name+'.log','w') as f:p=subprocess.run(['.venv/bin/python','.tmp/idle-prefetch/probe.py',name,'baseline' if mode=='control2' else 'prefetch'],env=env,stdout=f,stderr=subprocess.STDOUT)
  out.append(dict(mode=mode,group=i,exit_code=p.returncode));print(out[-1],flush=True)
Path('.tmp/idle-prefetch/exits.json').write_text(json.dumps(out,indent=2))
