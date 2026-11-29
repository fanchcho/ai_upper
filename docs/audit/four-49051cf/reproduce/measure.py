# 中文维护说明：实现 measure 对应的产品渲染或验证职责；边界见下方模块说明。
from pathlib import Path
from PIL import Image,ImageChops
import json,math
O=Path('docs/audit/four-49051cf');rows=[]
def diff(a,b):
 d=ImageChops.difference(a.convert('RGB'),b.convert('RGB'));c=d.split();m=ImageChops.lighter(ImageChops.lighter(c[0],c[1]),c[2]);mask=m.point(lambda v:255 if v>=2 else 0);return {'max':m.getextrema()[1],'ge2':mask.histogram()[255],'bbox':mask.getbbox()}
for theme in ['dark','light']:
 d=json.loads(json.loads((O/f'deva-{theme}-body-blocks.json').read_text())['result']['result']['value']);q=json.loads((O/f'qml-49051cf2e4-before-{theme}-chat.png.json').read_text());a=Image.open(O/f'deva-49051cf2e4-{theme}-chat-fixed.png');b=Image.open(O/f'qml-49051cf2e4-before-{theme}-chat.png');pair=Image.new('RGB',(2560,820));pair.paste(a,(0,0));pair.paste(b,(1280,0));pair.save(O/f'pair-49051cf2e4-{theme}.png')
 for tag,name in [('CODE','inlineCodeBox'),('INPUT','taskCheckbox')]:
  for i,(x,y) in enumerate(zip([z for z in d if z['tag']==tag],[z for z in q if z['name']==name])):
   r=x['rect'];keys=['x','y','width','height'];bb=[y['x'],y['y'],y['w'],y['h']];aa=[r[k] for k in keys];rows.append({'theme':theme,'type':tag,'index':i,'target':aa,'current':bb,'delta':[v-u for u,v in zip(aa,bb)]})
 for dpi in ['1.25','1.5']:
  p=O/f'qml-49051cf2e4-dpi{dpi}-{theme}-chat.png.json';data=json.loads(p.read_text());other=Image.open(p.with_suffix('')) if False else Image.open(O/f'qml-49051cf2e4-dpi{dpi}-{theme}-chat.png')
  for name in ['inlineCodeBox','taskCheckbox']:
   base=[z for z in q if z['name']==name];cur=[z for z in data if z['name']==name]
   for i,(x,y) in enumerate(zip(base,cur)):rows.append({'theme':theme,'dpi':dpi,'type':name,'index':i,'logical_delta':[y[k]-x[k] for k in ['x','y','w','h']],'screenshot_size':other.size})
(O/'page-metrics.json').write_text(json.dumps(rows,indent=2));print(rows)
s=[]
for dark in [False,True]:
 for phase in [0,.5,1]:
  a=Image.open(O/f'shadow-browser-{str(dark).lower()}-{phase}.png');b=Image.open(O/f'shadow-qt-{dark}-{phase}.png');s.append({'dark':dark,'phase':phase,'solid_browser':a.getpixel((20,20)),'solid_qt':b.getpixel((20,20)),'tail':diff(a.crop((250,390,390,420)),b.crop((250,390,390,420))),'scanline':[(y,a.getpixel((320,y)),b.getpixel((320,y))) for y in range(375,421)]});pair=Image.new('RGB',(1280,450));pair.paste(a,(0,0));pair.paste(b,(640,0));pair.save(O/f'shadow-pair-{dark}-{phase}.png')
(O/'shadow-metrics.json').write_text(json.dumps(s,indent=2));print(s)
