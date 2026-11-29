# 中文维护说明：实现 measure 对应的产品渲染或验证职责；边界见下方模块说明。
from pathlib import Path
from PIL import Image,ImageChops
import json,math,subprocess
R=Path.cwd();O=R/'docs/audit/avatar-8e3ea9f';head=json.loads((O/'verified-quick-capture.json').read_text())[0]['head'][:10]
def metric(a,b):
 d=ImageChops.difference(a.convert('RGB'),b.convert('RGB'));channels=d.split();mx=ImageChops.lighter(ImageChops.lighter(channels[0],channels[1]),channels[2]);m=mx.point(lambda v:255 if v>=2 else 0);count=m.histogram()[255];total=a.width*a.height
 return {'max_channel':mx.getextrema()[1],'ge2_pixels':count,'total_pixels':total,'ge2_percent':count/total*100,'bbox':m.getbbox()}

def pair(a,b,path):
 p=Image.new('RGB',(a.width*2,a.height));p.paste(a,(0,0));p.paste(b,(a.width,0));p.save(path)
rows=[]
for theme in ['dark','light']:
 dom=json.loads((O/f'deva-8e3ea9f20d-{theme}-quick-seven.json').read_text());after=json.loads((O/f'qml-{head}-{theme}-quick-seven.json').read_text());before=json.loads((O/f'qml-8e3ea9f20d-{theme}-quick-seven.json').read_text());ref=Image.open(O/f'deva-8e3ea9f20d-{theme}-quick-seven.png')
 for stage,data,tag in [('before',before,'8e3ea9f20d'),('after',after,head)]:
  q=Image.open(O/f'qml-{tag}-{theme}-quick-seven.png');p=O/f'pair-{tag}-{theme}-quick-seven.png';pair(ref,q,p)
  for a,b in zip(dom,data):
   key=a['id'];assert b['id']==key;x,y,w,h=a['avatar'];roi=[int(x)-8,math.floor(y)-12,int(x+w)+8,math.ceil(y+h)+4];aimg=ref.crop(roi);bimg=q.crop(roi);p=O/f'pair-{tag}-{theme}-{key}.png';pair(aimg,bimg,p)
   m=metric(aimg,bimg);m.update(id=key,theme=theme,stage=stage,head=tag,avatar_bbox=a['avatar'],bbox_delta=[v-u for u,v in zip(a['avatar'],b['avatar'])],card_bbox_delta=[v-u for u,v in zip(a['card'],b['card'])],image_bbox=b['image'],roi=roi,pair=str(p),clip_qml=[r['clip'] for r in b['ancestors'][:4]],clip_original=[r['overflow'] for r in a['styles']],container_radius=[r['borderRadius'] for r in a['styles']]);rows.append(m)
(O/'avatar-metrics.json').write_text(json.dumps(rows,indent=2));print('page before/after:')
for r in rows:print(r['stage'],r['theme'],r['id'],r['ge2_pixels'],round(r['ge2_percent'],2),r['max_channel'],r['bbox'])
C=O/'controls';matrix=json.loads((C/'matrix.json').read_text());results=[];equiv=[]
for r in matrix:
 if not Path(r['browser']).exists():continue
 a=Image.open(r['browser']);b=Image.open(r['qt']);m=metric(a,b);m.update(r);m['pair']=str(C/('pair-'+r['name']+'.png'));pair(a,b,m['pair']);results.append(m)
(C/'results.json').write_text(json.dumps(results,indent=2));print('controls',len(results))
