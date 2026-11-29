# 中文维护说明：实现 source_values 对应的产品渲染或验证职责；边界见下方模块说明。
from pathlib import Path
import re,json,xml.etree.ElementTree as ET,hashlib
O=Path('docs/audit/avatar-8e3ea9f');ns='{http://www.w3.org/2000/svg}';rows=[]
def paths(root):
 styles=dict(re.findall(r'(--hm-[\w-]+):\s*([^;]+)',root.get('style','')))
 def resolve(v):return re.sub(r'var\((--hm-[\w-]+)(?:,\s*([^)]*))?\)',lambda m:styles.get(m[1],m[2] or 'none'),v)
 def walk(node,transforms):
  if node.get('transform'):transforms=transforms+[node.get('transform')]
  if node.tag==ns+'path' and node.get('fill')!='none' and 'stroke:' not in node.get('style',''):
   yield {'d':node.get('d'),'fill':resolve(node.get('fill','black')).lower(),'transforms':transforms}
  for c in node:yield from walk(c,transforms)
 return [r for e in root if e.tag not in [ns+'defs',ns+'title'] for r in walk(e,[])]
for theme in ['dark','light']:
 for key in ['analyst','designer','general','reviewer','tester','writer','xiaomajiang']:
  d=ET.parse(O/f'deva-8e3ea9f20d-{theme}-{key}.svg').getroot();q=ET.parse(O/f'qml-8e3ea9f20d-{theme}-quick-seven-{key}.svg').getroot();dp,qp=paths(d),paths(q)
  rows.append({'id':key,'theme':theme,'deva_visible_paths':len(dp),'qml_visible_paths':len(qp),'same_d_fill_transform':dp==qp,'mismatch':[(a,b) for a,b in zip(dp,qp) if a!=b],'viewBox':[d.get('viewBox'),q.get('viewBox')],'deva_clips':[ET.tostring(c).decode() for c in d.find(ns+'defs')],'qml_clips':[ET.tostring(c).decode() for c in q.find(ns+'defs')],'scale':48/72,'nominal_origin_in_svg':[4,12],'css_radius':0,'body_circle_radius_px':24})
(O/'source-values.json').write_text(json.dumps(rows,indent=2));print([(r['id'],r['theme'],r['same_d_fill_transform'],r['deva_visible_paths']) for r in rows])
