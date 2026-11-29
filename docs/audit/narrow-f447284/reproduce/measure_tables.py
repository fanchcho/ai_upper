# 中文维护说明：实现 measure_tables 对应的产品渲染或验证职责；边界见下方模块说明。
from pathlib import Path
import json,math
from PIL import Image,ImageDraw,ImageChops
O=Path('docs/audit/narrow-f447284');result=[]
def measure(a,b):
 d=ImageChops.difference(a.convert('RGB'),b.convert('RGB'));channels=d.split();m=ImageChops.lighter(ImageChops.lighter(channels[0],channels[1]),channels[2]);mask=m.point(lambda x:255 if x>=2 else 0);count=mask.histogram()[255];return dict(max_channel=m.getextrema()[1],pixels_ge2=count,ratio=count/(a.width*a.height),bbox=mask.getbbox())

for scale in [1,1.25,1.5]:
 after=json.loads((O/f'table-after-dpi{scale}.json').read_text());before=json.loads((O/f'table-before-replay-dpi{scale}.json').read_text())
 for a in after:
  theme=a['theme'];width=a['width'];b=next(x for x in before if x['theme']==theme and x['width']==width)
  refp=O/f'table-deva-dpi{scale}-{theme}-{width}.json';r=json.loads(json.loads(refp.read_text())['result']['result']['value']);cols=[x['rect']['width'] for x in r['cells'][:3]];ah=[v-u for u,v in zip(a['row_lines'],a['row_lines'][1:])];bh=[v-u for u,v in zip(b['row_lines'],b['row_lines'][1:])];aw=[v-u for u,v in zip(a['column_lines'],a['column_lines'][1:])];bw=[v-u for u,v in zip(b['column_lines'],b['column_lines'][1:])];wraps=[c['wraps'] for c in r['cells']];wrap_match=[c for row in a['wraps'] for c in row]==wraps
  refim=O/f'table-deva-dpi{scale}-{theme}-{width}.png';images=[Image.open(x).convert('RGB') for x in [refim,b['file'],a['file']]]
  crop=(math.floor(487*scale),math.floor(84*scale),math.ceil((490+max(sum(cols),sum(aw),sum(bw)))*scale),math.ceil((89+max(sum(ah),sum(bh),sum(x['height'] for x in r['rows'])))*scale));crops=[im.crop(crop) for im in images]
  metrics={'before':measure(crops[0],crops[1]),'after':measure(crops[0],crops[2])};W,H=crops[0].size;panel=Image.new('RGB',(W*3,H+28),'white');draw=ImageDraw.Draw(panel)
  for i,(label,im) in enumerate(zip(['Electron','QML before f447284','QML after '+a['renderer_source']],crops)):panel.paste(im,(W*i,28));draw.text((W*i+4,5),label,fill='black')
  out=O/f'pair-{a["renderer_source"]}-dpi{scale}-{theme}-{width}.png';panel.save(out)
  entry=dict(scale=scale,theme=theme,width=width,target_columns=cols,before_columns=bw,after_columns=aw,target_heights=[x['height'] for x in r['rows']],before_heights=bh,after_heights=ah,wraps_match=wrap_match,selection=a['selectedText'],selection_cells=a['cells'],metrics=metrics,crop=crop,pair=str(out.resolve()),reference=str(refim.resolve()),before=b['file'],after=a['file']);result.append(entry)
(O/'table-results.json').write_text(json.dumps(result,indent=2))
print('groups',len(result),'columns',sum(r['target_columns']==r['after_columns'] for r in result),'heights',sum(r['target_heights']==r['after_heights'] for r in result),'wraps',sum(r['wraps_match'] for r in result),'selection',sum(r['selection']=='two\tthree\nfive\tsix' for r in result))
