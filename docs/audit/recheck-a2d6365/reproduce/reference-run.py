# 中文维护说明：实现 reference-run 对应的产品渲染或验证职责；边界见下方模块说明。
from pathlib import Path
import subprocess,shutil,json,os
R=Path.cwd();O=R/'docs/audit/recheck-a2d6365';T=Path('/tmp/ai-upper-close-b2b1844e6d/.tmp');home=Path('/tmp/ai-upper-recheck/.tmp/reference')
rejected=O/'rejected-empty-personas';rejected.mkdir(exist_ok=True)
for f in O.glob('deva-reference-a2d6365-*'):shutil.move(str(f),rejected/f.name)
(home/'personas').mkdir(exist_ok=True)
for n in ['general.md','xiaomajiang.md']:shutil.copyfile(T/'seed-dark/personas'/n,home/'personas'/n)
with (O/'reference.log').open('w') as log:subprocess.run(['node','.tmp/recheck-a2d6365/reference.mjs'],stdout=log,stderr=subprocess.STDOUT,check=True)
for n in ['quick-reference.mjs','reference.mjs']:
 s=(R/'.tmp/body-6277a2e490'/n).read_text().replace('docs/audit/body-6277a2e490',str(O)).replace('9346','9347').replace('deva-63e5e18eee','deva-reference-a2d6365')
 if n=='reference.mjs':s=s.replace("await shot(theme,'chat-fixed');","await call('Input.dispatchMouseEvent',{type:'mouseMoved',x:5,y:5});await shot(theme,'chat-fixed');")
 (R/'.tmp/recheck-a2d6365'/('body-'+n)).write_text(s)
shutil.copytree(T/'seed-dark/personas',home/'personas',dirs_exist_ok=True)
with (O/'quick-reference.log').open('w') as log:subprocess.run(['node','.tmp/recheck-a2d6365/body-quick-reference.mjs'],stdout=log,stderr=subprocess.STDOUT,check=True)
# Body fixture uses the original two personas; seven-person coverage is a distinct state.
for n in ['analyst','designer','reviewer','tester','writer']:(home/'personas'/(n+'.md')).unlink()
shutil.copytree(T/'fixture/data',home/'data',dirs_exist_ok=True)
with (O/'body-reference.log').open('w') as log:subprocess.run(['node','.tmp/recheck-a2d6365/body-reference.mjs'],stdout=log,stderr=subprocess.STDOUT,check=True)
print('REFERENCE_COMPLETE',flush=True)
