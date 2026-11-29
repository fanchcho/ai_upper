# 中文维护说明：实现 vector_measure 对应的产品渲染或验证职责；边界见下方模块说明。
exec(open('.tmp/avatar-8e3ea9f/measure.py').read().split('rows=[]')[0])
rows=[]
for r in json.loads((O/'controls/matrix-vector.json').read_text()):
 a=Image.open(r['browser']);b=Image.open(r['qt']);m=metric(a,b);m.update(r);m['pair']=str(O/'controls'/('pair-'+r['name']+'.png'));pair(a,b,m['pair']);rows.append(m)
(O/'controls/vector-results.json').write_text(json.dumps(rows,indent=2))
print([(r['id'],r['scale'],r['phase'],r['ge2_pixels'],r['max_channel']) for r in rows if r['theme']=='dark'])
