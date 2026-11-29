# 中文维护说明：实现 task-metrics 对应的产品渲染或验证职责；边界见下方模块说明。
exec(open('.tmp/last-70ab144/measure.py').read().split('for theme in')[0])
rows=[]
for theme in ['dark','light']:
 ref=Image.open(O/f'deva-reference-a2d6365-{theme}-chat-fixed.png').convert('RGB')
 r=json.loads(json.loads((O/f'deva-{theme}-body-blocks.json').read_text())['result']['result']['value']);r=[x for x in r if x['tag']=='INPUT']
 for phase,tag in [('before','1e4902a272'),('after',h)]:
  q=json.loads((O/f'qml-{tag}-{theme}-chat.png.json').read_text());q=[x for x in q if x['name']=='taskCheckbox'];im=Image.open(O/f'qml-{tag}-{theme}-chat.png').convert('RGB')
  for i,(a,b) in enumerate(zip(r,q)):
   a=a['rect'];ra=ref.crop((round(a['x']),round(a['y']),round(a['x'])+13,round(a['y'])+13));rb=im.crop((round(b['x']),round(b['y']),round(b['x'])+13,round(b['y'])+13));ra.save(O/'crop-ref.png');rb.save(O/'crop-qt.png');rows.append({'theme':theme,'phase':phase,'index':i,'dy':b['y']-a['y'],**diff(O/'crop-ref.png',O/'crop-qt.png',f'{h}-task-{theme}-{phase}-{i}')})
  diff(O/f'deva-reference-a2d6365-{theme}-chat-fixed.png',O/f'qml-{tag}-{theme}-chat.png',f'{h}-body-{theme}-{phase}-pair')
 diff(O/f'qml-1e4902a272-{theme}-chat.png',O/f'qml-{h}-{theme}-chat.png',f'{h}-body-{theme}-before-after')
(O/'task-metrics.json').write_text(json.dumps(rows,indent=2));print([(x['theme'],x['phase'],x['index'],x['max'],x['ge2']) for x in rows])
controls=[]
for dark in ['true','false']:
 for checked in ['true','false']:
  for scale in [1,2]:
   for phase in ['0','0.5','1']:
    controls.append({'dark':dark,'checked':checked,'scale':scale,'phase':phase,**diff(O/f'native-{dark}-{checked}-{scale}-{phase}.png',O/f'qt-native-{dark}-{checked}-{scale}-{phase}.png',f'native-pair-{dark}-{checked}-{scale}-{phase}')})
(O/'native-metrics.json').write_text(json.dumps(controls,indent=2));print('NATIVE',[(x['dark'],x['checked'],x['scale'],x['phase'],x['max'],x['ge2']) for x in controls])
