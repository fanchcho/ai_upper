# 中文维护说明：实现 measure 对应的产品渲染或验证职责；边界见下方模块说明。
from pathlib import Path
s=Path('.tmp/body-6277a2e490/measure.py').read_text().replace("O=R/'docs/audit/body-6277a2e490'","O=R/'docs/audit/recheck-a2d6365'").replace('deva-63e5e18eee','deva-reference-a2d6365').replace("before=O/f'qml-6277a2e490-{theme}-chat.png'","before=R/f'docs/audit/body-6277a2e490/qml-6277a2e490-{theme}-chat.png'")
exec(compile(s,'current-body-measure','exec'))
for theme in ['dark','light']:
 for page in ['empty','settings-general','settings-models','settings-extensions','settings-about','skill-detail','roles-popup']:
  ref=O/f'deva-reference-a2d6365-{theme}-{page}.png';qml=O/f'qml-{head}-{theme}-{page}.png'
  rows.append({'page':page,'theme':theme,'scope':'full','phase':'after',**diff(ref,qml,f'{head}-{theme}-{page}')})
 for state in ['saved']:
  ref=O/f'os/deva-{state}-{theme}.png';qml=O/f'os/{theme}-secret-real-os-{state}.png'
  rows.append({'page':'secret-'+state,'theme':theme,'scope':'full','phase':'after',**diff(ref,qml,f'{head}-{theme}-secret-{state}')})
(O/f'page-metrics-{head}.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
