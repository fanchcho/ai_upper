# 中文维护说明：实现 page_controls_measure 对应的产品渲染或验证职责；边界见下方模块说明。
exec(open('.tmp/avatar-8e3ea9f/measure.py').read().split('rows=[]')[0])
results=[]
for r in json.loads((O/'controls/matrix-page.json').read_text()):
 a=Image.open(r['browser']);b=Image.open(r['qt']);m=metric(a,b);pair(a,b,O/'controls'/('pair-'+r['name']+'.png'));m.update(r)
 # Compare page crop to the control, translating only by their known logical origins.
 dom=json.loads((O/f'deva-8e3ea9f20d-{r["theme"]}-quick-seven.json').read_text());row=next(x for x in dom if x['id']==r['id']);x,y,w,h=row['avatar'];roi=(int(x)-8,math.floor(y)-12,int(x+w)+8,math.ceil(y+h)+4);local=(8,4,72,69)
 page_q=Image.open(O/f'qml-{head}-{r["theme"]}-quick-seven.png').crop(roi);page_b=Image.open(O/f'deva-8e3ea9f20d-{r["theme"]}-quick-seven.png').crop(roi)
 m['qt_control_vs_page']=metric(page_q,b.crop(local));m['browser_control_vs_page']=metric(page_b,a.crop(local));m['page_phase_control_diff']=metric(a.crop(local),b.crop(local))
 original=Image.open(O/'controls'/f'browser-original-{r["theme"]}-{r["id"]}.png');m['original_browser_vs_page']=metric(page_b,original.crop(local))
 results.append(m)
(O/'controls/page-results.json').write_text(json.dumps(results,indent=2))
for r in results:print(r['theme'],r['id'],'control',r['ge2_pixels'],r['max_channel'],'qt vs page',r['qt_control_vs_page'],'browser vs page',r['browser_control_vs_page'])
