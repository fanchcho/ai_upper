# 中文维护说明：实现 shots 对应的产品渲染或验证职责；边界见下方模块说明。
from pathlib import Path
import subprocess,os,json,shutil
R=Path.cwd();O=R/'docs/audit/recheck-a2d6365';T=Path('/tmp/ai-upper-close-b2b1844e6d/.tmp');head=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip();P=R/'.venv/bin/python'
e=os.environ.copy();e.update(FONTCONFIG_FILE=str(R/'.tmp/close-b2b1844e6d/fonts.conf'),LD_LIBRARY_PATH=':'.join(str(R/p) for p in ['.tmp/wm/usr/lib/aarch64-linux-gnu','.tmp/extensions-complete/runtime/usr/lib/aarch64-linux-gnu']),TMPDIR=str(R/'.tmp/close-b2b1844e6d'),QT_QPA_PLATFORM='offscreen',QT_QUICK_BACKEND='software',DEVA_ASSETS_DIR=str(R/'app/assets'))
rows=[]
for theme in ['dark','light']:
 for page in ['chat','empty','settings-general','settings-models','settings-extensions','settings-about','skill-detail','roles-popup']:
  target=T/('final-'+head[:10]+'-'+theme+'-'+page);target.mkdir(exist_ok=True)
  cfg=json.loads((T/('seed-'+theme)/'config.json').read_text());cfg['theme']=theme;cfg['skills']={};(target/'config.json').write_text(json.dumps(cfg))
  skill=target/'skills/alpha';skill.mkdir(parents=True,exist_ok=True);(skill/'SKILL.md').write_text('---\nname: alpha\ndescription: Audit skill\n---\n# alpha\n\nDetailed instructions.\n')
  if page=='chat':shutil.copytree(T/'fixture/data',target/'data',dirs_exist_ok=True)
  name=f'qml-{head[:10]}-{theme}-{page}';env=e|{'AI_UPPER_HOME':str(target),'AI_UPPER_HEADLESS':'1','AI_UPPER_QML_PAGE':('settings-extensions' if page in ['skill-detail','roles-popup'] else page),'AI_UPPER_QML_SHOT':str(O/(name+'.png'))}
  cmd=[str(P),'.tmp/close-b2b1844e6d/qml-detail-retry.py',page] if page in ['skill-detail','roles-popup'] else [str(P),'.tmp/close-b2b1844e6d/inspect-main.py']
  with (O/(name+'.log')).open('w') as f:r=subprocess.run(cmd,env=env,stdout=f,stderr=subprocess.STDOUT,timeout=90)
  rows.append({'name':name,'command':cmd,'AI_UPPER_HOME':str(target),'head':head,'exit_code':r.returncode});print(name,r.returncode,flush=True)
(O/'verified-qml-capture.json').write_text(json.dumps(rows,indent=2))
