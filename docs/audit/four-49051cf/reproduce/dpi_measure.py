# 中文维护说明：实现 dpi_measure 对应的产品渲染或验证职责；边界见下方模块说明。
exec(open('.tmp/four-49051cf/measure.py').read().split('for theme in')[0])
rows=[]
for dpi in ['1.25','1.5']:
 for theme in ['dark','light']:
  a=Image.open(O/f'deva-49051cf2e4-{theme}-dpi{dpi}.png');b=Image.open(O/f'qml-49051cf2e4-dpi{dpi}-{theme}-chat.png');p=Image.new('RGB',(a.width+b.width,max(a.height,b.height)));p.paste(a,(0,0));p.paste(b,(a.width,0));p.save(O/f'pair-49051cf2e4-dpi{dpi}-{theme}.png')
  d=json.loads(json.loads((O/f'deva-dpi{dpi}-{theme}-body-blocks.json').read_text())['result']['result']['value']);q=json.loads((O/f'qml-49051cf2e4-dpi{dpi}-{theme}-chat.png.json').read_text())
  for tag,name in [('CODE','inlineCodeBox'),('INPUT','taskCheckbox')]:
   for i,(x,y) in enumerate(zip([z for z in d if z['tag']==tag],[z for z in q if z['name']==name])):
    r=x['rect'];roi=(math.floor(r['x']*float(dpi)),math.floor(r['y']*float(dpi)),math.ceil((r['right']+2)*float(dpi)),math.ceil((r['bottom']+2)*float(dpi)));rows.append({'dpi':dpi,'theme':theme,'type':tag,'index':i,'logical_delta':[y[k]-r[j] for k,j in [('x','x'),('y','y'),('w','width'),('h','height')]],'physical_roi':roi,'pixels':diff(a.crop(roi),b.crop(roi))})
(O/'dpi-metrics.json').write_text(json.dumps(rows,indent=2));print(rows)
