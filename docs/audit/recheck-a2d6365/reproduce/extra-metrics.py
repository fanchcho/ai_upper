# 中文维护说明：实现 extra-metrics 对应的产品渲染或验证职责；边界见下方模块说明。
from pathlib import Path
from PIL import Image,ImageChops
import json,subprocess
R=Path.cwd();O=R/'docs/audit/recheck-a2d6365';h=subprocess.check_output(['git','rev-parse','--short=10','HEAD'],text=True).strip()
rows=[]
for t in ['dark','light']:
 q=json.loads((O/f'qml-{h}-{t}-roles-popup.png.json').read_text());r=json.loads(json.loads((O/f'deva-reference-a2d6365-{t}-roles-popup.json').read_text())['result']['result']['value'])
 for name,css in [('extensionRolesTrigger','select is-open'),('Popup','select-menu')]:
  a=next(x for x in r['geometry'] if x['cls']==css)['rect'];b=next(x for x in q if x['name']==name and x['visible']);rows.append({'theme':t,'element':name,'reference':a,'qml':b,'dx':b['x']-a['x'],'dy':b['y']-a['y'],'dw':b['w']-a['width'],'dh':b['h']-a['height']})
 im=Image.open(O/f'qml-{h}-{t}-settings-about.png');ref=Image.open(O/f'deva-reference-a2d6365-{t}-settings-about.png')
 rows.append({'theme':t,'element':'settings-bottom-corners','coordinates':[[280,689],[281,688],[290,680],[999,689]],'qml':[im.getpixel(p) for p in [(280,689),(281,688),(290,680),(999,689)]],'reference':[ref.getpixel(p) for p in [(280,689),(281,688),(290,680),(999,689)]]})
(O/f'roles-corners-{h}.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
# Native screenshot includes the 1280x820 application at screen (60,40).
a=Image.open(O/'electron-native-screen-a2d6365.png').convert('RGB').crop((60+1184,40,60+1280,80));b=Image.open(O/f'qml-{h}-light-settings-about.png').convert('RGB').crop((1184,0,1280,40));d=ImageChops.difference(a,b);m=ImageChops.lighter(ImageChops.lighter(d.split()[0],d.split()[1]),d.split()[2]).point(lambda x:255 if x>=2 else 0);pair=Image.new('RGB',(192,40));pair.paste(a,(0,0));pair.paste(b,(96,0));pair.resize((1152,240),Image.Resampling.NEAREST).save(O/f'native-controls-{h}-pair.png')
(O/'native-controls-metrics.json').write_text(json.dumps({'reference_screen_rect':[1244,40,1340,80],'qml_rect':[1184,0,1280,40],'max':max(c.getextrema()[1] for c in d.split()),'ge2':m.histogram()[255],'bbox':m.getbbox(),'total':3840},indent=2))
