# 中文维护说明：实现 body-measure 对应的产品渲染或验证职责；边界见下方模块说明。
from pathlib import Path
from PIL import Image, ImageChops
import json,subprocess
R=Path.cwd();O=R/'docs/audit/body-6277a2e490'
head=subprocess.check_output(['git','rev-parse','--short=10','HEAD'],text=True).strip()
def diff(a,b,name,box=None):
 ia=Image.open(a).convert('RGB');ib=Image.open(b).convert('RGB')
 if box:ia=ia.crop(box);ib=ib.crop(box)
 d=ImageChops.difference(ia,ib);channels=d.split();maximum=max(c.getextrema()[1] for c in channels);m=ImageChops.lighter(ImageChops.lighter(channels[0],channels[1]),channels[2]);mask=m.point(lambda x:255 if x>=2 else 0);count=mask.histogram()[255]
 pair=Image.new('RGB',(ia.width*2,ia.height));pair.paste(ia,(0,0));pair.paste(ib,(ia.width,0));pair.save(O/(name+'-pair.png'));mask.save(O/(name+'-mask.png'))
 return {'reference':str(Path(a).resolve()),'qml':str(Path(b).resolve()),'pair':str(O/(name+'-pair.png')),'crop':box,'max_channel_diff':maximum,'pixels_ge2':count,'ratio':count/(ia.width*ia.height),'bbox_local':mask.getbbox()}
rows=[];geo=[];quick=[];inline=[]
for theme in ['dark','light']:
 ref=O/f'deva-63e5e18eee-{theme}-chat-fixed.png';final=O/f'qml-{head}-{theme}-chat.png';before=O/f'qml-6277a2e490-{theme}-chat.png'
 for phase,im in [('before',before),('after',final)]:
  for scope,box in [('full',None),('body',(480,75,1190,595))]:
   rows.append({'page':'正文','theme':theme,'phase':phase,'scope':scope,**diff(ref,im,f'{head}-{theme}-chat-{phase}-{scope}',box)})
 diff(before,final,f'{head}-{theme}-chat-before-after')
 refq=O/f'deva-63e5e18eee-{theme}-quick-seven.png';qmlq=O/f'qml-{head}-{theme}-quick-seven.png'
 rows.append({'page':'首启七角色','theme':theme,'phase':'after','scope':'full',**diff(refq,qmlq,f'{head}-{theme}-quick-seven')})
 r=json.loads(json.loads((O/f'deva-{theme}-body-blocks.json').read_text())['result']['result']['value'])
 b=json.loads(Path(str(final)+'.blocks.json').read_text());v=json.loads(Path(str(final)+'.json').read_text())
 def element(tag,contains=''):return next(x for x in r if x['tag']==tag and contains in x['text'])['rect']
 def block(text):return next(x for x in b['blocks'] if text in x['text'])
 grid=next(x for x in v if x['name']=='tableGrid');quote=next(x for x in v if x['name']=='quoteBar' and x['visible']);rule=b['frames'][-1]
 pairs=[('表格',element('TABLE'),grid),('要点段落',element('P','要点'),block('要点')),('有序列表',element('OL'),block('\t1.')),('无序任务列表',element('UL','已完成'),block('\t•')),('外层引用',element('BLOCKQUOTE','引用第一层'),quote),('分隔线',element('HR'),rule)]
 for label,a,z in pairs:geo.append({'theme':theme,'block':label,'reference':[a['x'],a['y']],'qml':[z['x'],z['y']],'dx':z['x']-a['x'],'dy':z['y']-a['y']})
 rr=json.loads(json.loads((O/f'deva-{theme}-quick-seven.json').read_text())['result']['result']['value']);rc=[x for x in rr if x['cls']=='cf-qcard']
 qq=json.loads(Path(str(qmlq)+'.json').read_text());qc=[]
 for x in qq:
  if x['visible'] and x['w']==130 and x['h']>100 and (x['x'],x['y']) not in [(y['x'],y['y']) for y in qc]:qc.append(x)
 assert len(rc)==len(qc)==7,(len(rc),len(qc))
 for z in qc:
  z['persona']=next(t['text'] for t in qq if t['text'] in [a['text'].split('\n')[0] for a in rc] and z['x']<=t['x']<z['x']+130 and z['y']<=t['y']<z['y']+z['h'])
 for index,a in enumerate(rc):
  z=next(z for z in qc if z['persona']==a['text'].split('\n')[0])
  rect=a['rect'];quick.append({'theme':theme,'index':index,'name':a['text'].split('\n')[0],'reference':rect,'qml':z,'dx':z['x']-rect['x'],'dy':z['y']-rect['y'],'dw':z['w']-rect['width'],'dh':z['h']-rect['height']})
 for tag,name in [('CODE','inlineCodeBox'),('INPUT','taskCheckbox')]:
  rs=[x for x in r if x['tag']==tag];qs=[x for x in v if x['name']==name]
  for i,(a,z) in enumerate(zip(rs,qs)):
   rect=a['rect'];inline.append({'theme':theme,'type':name,'index':i,'text':a['text'],'reference':rect,'qml':z,'dx':z['x']-rect['x'],'dy':z['y']-rect['y'],'dw':z['w']-rect['width'],'dh':z['h']-rect['height']})
   box=lambda x,y,w,h:(round(x),round(y),round(x+w),round(y+h))
   # Tight crops are a declared shape-only comparison, without resampling.
   aa=Image.open(ref).crop(box(rect['x'],rect['y'],rect['width'],rect['height']));bb=Image.open(final).crop(box(z['x'],z['y'],z['w'],z['h']))
   canvas=Image.new('RGB',(max(aa.width,bb.width)*2,max(aa.height,bb.height)),(127,127,127));canvas.paste(aa,(0,0));canvas.paste(bb,(max(aa.width,bb.width),0));canvas.resize((canvas.width*6,canvas.height*6),Image.Resampling.NEAREST).save(O/f'{head}-{theme}-{name}-{i}-shape-pair.png')
for name,data in [('page-metrics',rows),('body-six-blocks',geo),('quick-seven-geometry',quick),('inline-geometry',inline)]:
 (O/(name+'-'+head+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2))
print(json.dumps({'head':head,'pages':[(x['page'],x['theme'],x['phase'],x['scope'],x['pixels_ge2'],round(x['ratio']*100,3)) for x in rows],'six_blocks':geo},ensure_ascii=False,indent=2))
