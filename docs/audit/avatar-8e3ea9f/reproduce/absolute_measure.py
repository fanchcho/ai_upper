# 中文维护说明：实现 absolute_measure 对应的产品渲染或验证职责；边界见下方模块说明。
exec(open('.tmp/avatar-8e3ea9f/measure.py').read().split('rows=[]')[0])
results=[]
for row in json.loads((O/'controls/page-results.json').read_text()):
 theme,key=row['theme'],row['id'];a=Image.open(O/'controls'/f'browser-absolute-generated-{theme}-{key}.png');b=Image.open(row['qt']);original=Image.open(O/'controls'/f'browser-absolute-original-{theme}-{key}.png');p=O/'controls'/f'pair-absolute-{theme}-{key}.png';pair(a,b,p)
 d=next(r for r in json.loads((O/f'deva-8e3ea9f20d-{theme}-quick-seven.json').read_text()) if r['id']==key);x,y,_,_=d['avatar'];page=Image.open(O/f'deva-8e3ea9f20d-{theme}-quick-seven.png').crop((x-16,math.floor(y)-16,x+64,math.floor(y)+64))
 result={'id':key,'theme':theme,'pair':str(p),'same_input_qt_browser':metric(a,b),'original_vs_page':metric(original.crop((8,4,72,69)),page.crop((8,4,72,69))),'generated_vs_original':metric(a.crop((8,4,72,69)),original.crop((8,4,72,69))),'absolute_vs_small_canvas':metric(a,Image.open(row['browser']))}
 results.append(result)
(O/'controls/absolute-results.json').write_text(json.dumps(results,indent=2))
for r in results:print(r)

eq=[]
for r in results:
    eq.append(dict(id=r['id'],theme=r['theme'],**r['generated_vs_original'],generated=str(O/f'controls/browser-absolute-generated-{r["theme"]}-{r["id"]}.png'),original=str(O/f'controls/browser-absolute-original-{r["theme"]}-{r["id"]}.png')))
(O/'controls/source-equivalence.json').write_text(json.dumps(eq,indent=2))
