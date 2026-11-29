# 中文维护说明：实现 measure 对应的产品渲染或验证职责；边界见下方模块说明。
from pathlib import Path
import json,subprocess
from PIL import Image,ImageChops
O=Path('docs/audit/last-70ab144');h=subprocess.check_output(['git','rev-parse','--short=10','HEAD'],text=True).strip();rows=[];pages=[]
def diff(a,b,name):
 a=Image.open(a).convert('RGB');b=Image.open(b).convert('RGB');d=ImageChops.difference(a,b);ch=d.split();m=ImageChops.lighter(ImageChops.lighter(ch[0],ch[1]),ch[2]).point(lambda v:255 if v>=2 else 0);pair=Image.new('RGB',(a.width*2,a.height));pair.paste(a);pair.paste(b,(a.width,0));pair.save(O/(name+'.png'));return {'max':max(c.getextrema()[1] for c in ch),'ge2':m.histogram()[255],'ratio':m.histogram()[255]/(a.width*a.height),'bbox':m.getbbox(),'pair':str((O/(name+'.png')).resolve())}
for theme in ['dark','light']:
 ref=json.loads(json.loads((O/f'deva-{theme}-quick-seven.json').read_text())['result']['result']['value']);ref=[r for r in ref if r['cls']=='cf-qcard']
 for phase,tag in [('before','70ab14488b'),('after',h)]:
  q=json.loads((O/f'qml-{tag}-{theme}-quick-seven.png.json').read_text());cards=[]
  for x in q:
   if x['visible'] and x['w']==130 and x['h']>100 and (x['x'],x['y']) not in [(c['x'],c['y']) for c in cards]:cards.append(x)
  assert len(cards)==7
  for a in ref:
   name=a['text'].split('\n')[0];label=next(x for x in q if x['visible'] and x['text']==name);b=next(c for c in cards if c['x']<=label['x']<c['x']+130 and c['y']<=label['y']<c['y']+c['h']);r=a['rect'];rows.append({'theme':theme,'phase':phase,'name':name,'reference_bbox':[r['x'],r['y'],r['width'],r['height']],'qml_bbox':[b['x'],b['y'],b['w'],b['h']],'delta':[b['x']-r['x'],b['y']-r['y'],b['w']-r['width'],b['h']-r['height']]})
  pages.append({'theme':theme,'phase':phase,**diff(O/f'deva-reference-a2d6365-{theme}-quick-seven.png',O/f'qml-{tag}-{theme}-quick-seven.png',f'{h}-{theme}-{phase}-pair')})
(O/'cards.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2));(O/'pages.json').write_text(json.dumps(pages,indent=2));print('AFTER_DELTAS',[r['delta'] for r in rows if r['phase']=='after'])
controls=[]
for scale in [1,2]:
 for phase in ['0','0.5','1']:
  for a,b in [('svg','path'),('font','raw'),('browser-svg','path'),('browser-font','font')]:
   controls.append({'scale':scale,'phase':phase,'a':a,'b':b,**diff(O/f'control-{a}-{scale}-{phase}.png',O/f'control-{b}-{scale}-{phase}.png',f'control-pair-{a}-{b}-{scale}-{phase}')})
(O/'controls.json').write_text(json.dumps(controls,indent=2));print('CONTROLS',[(r['a'],r['scale'],r['phase'],r['max'],r['ge2']) for r in controls])
