# 中文维护说明：实现 native_measure 对应的产品渲染或验证职责；边界见下方模块说明。
exec(open('.tmp/four-49051cf/measure.py').read().split('for theme in')[0])
rows=[]
for dark in ['true','false']:
 for checked in ['true','false']:
  for scale in [1,2]:
   for phase in ['0','0.5','1']:
    a=Image.open(O/f'native-{dark}-{checked}-{scale}-{phase}.png').convert('RGB');b=Image.open(O/f'qt-native-{dark}-{checked}-{scale}-{phase}.png').convert('RGB');bg=a.getpixel((a.width-1,a.height-1));solid=Image.new('RGB',a.size,bg)
    def bounds(im):
     d=ImageChops.difference(im,solid);c=d.split();return ImageChops.lighter(ImageChops.lighter(c[0],c[1]),c[2]).point(lambda v:255 if v>=2 else 0).getbbox()
    rows.append({'dark':dark,'checked':checked,'scale':scale,'phase':phase,'browser_bbox':bounds(a),'qt_bbox':bounds(b),'pixels':diff(a,b)})
(O/'native-metrics.json').write_text(json.dumps(rows,indent=2));print(json.dumps(rows,indent=2))
