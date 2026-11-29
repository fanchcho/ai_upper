# 中文维护说明：实现 compare_sources 对应的产品渲染或验证职责；边界见下方模块说明。
from pathlib import Path
import json,xml.etree.ElementTree as E,re,hashlib
O=Path('docs/audit/avatar-8e3ea9f');rows=[]
ns={'s':'http://www.w3.org/2000/svg'}
for theme in ['dark','light']:
 d=json.loads((O/f'deva-8e3ea9f20d-{theme}-quick-seven.json').read_text());q=json.loads((O/f'qml-8e3ea9f20d-{theme}-quick-seven.json').read_text())
 for a,b in zip(d,q):
  de=E.fromstring(a['svg']);qe=E.fromstring(b['source'].split(',',1)[1] if '<' in b['source'].split(',',1)[1] else __import__('urllib.parse',fromlist=['unquote']).unquote(b['source'].split(',',1)[1]))
  dp=[e.attrib['d'] for e in de.findall('.//s:path',ns) if 'd' in e.attrib];qp=[e.attrib['d'] for e in qe.findall('.//s:path',ns) if 'd' in e.attrib]
  rows.append({'id':a['id'],'theme':theme,'bbox_delta':[y-x for x,y in zip(a['avatar'],b['avatar'])],'paths_deva':len(dp),'paths_qml':len(qp),'unmatched_deva':list(set(dp)-set(qp))[:4],'unmatched_qml':list(set(qp)-set(dp))[:4],'viewBox':[de.get('viewBox'),qe.get('viewBox')],'card_bg':a['styles'][0]['backgroundColor'],'ancestors_qml':b['ancestors']})
(O/'source-comparison.json').write_text(json.dumps(rows,indent=2));print(json.dumps([{k:v for k,v in r.items() if k!='ancestors_qml'} for r in rows[:7]],indent=2))
