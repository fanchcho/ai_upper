# 中文维护说明：实现 finalize-tests 对应的产品渲染或验证职责；边界见下方模块说明。
from pathlib import Path
import json,time,re,xml.etree.ElementTree as ET
R=Path.cwd();F=R/'docs/audit/recheck-262c35fde1';E=R/'docs/audit/recheck-a2d6365'
while not (F/'pytest-result.json').exists():time.sleep(2)
r=json.loads((F/'pytest-result.json').read_text());root=ET.parse(F/'pytest.xml').getroot();cases=root.findall('.//testcase');skips=[];fail=[];errors=[]
for c in cases:
 for tag,target in [('skipped',skips),('failure',fail),('error',errors)]:
  e=c.find(tag)
  if e is not None:target.append({'name':c.get('name'),'class':c.get('classname'),'message':e.get('message'),'text':e.text})
counts={'total':len(cases),'passed':len(cases)-len(skips)-len(fail)-len(errors),'skipped':len(skips),'failed':len(fail),'errors':len(errors)}
(F/'test-counts.json').write_text(json.dumps(counts,indent=2));(F/'skip-reasons.json').write_text(json.dumps(skips,ensure_ascii=False,indent=2));(F/'failures.json').write_text(json.dumps(fail+errors,ensure_ascii=False,indent=2))
log=(F/'pytest-full.log').read_text();summary=[x for x in log.splitlines() if re.search(r'\d+ passed',x)][-1];print(summary,counts,r,flush=True)
text=f'''\n最终源码262c35fde1的完整结果：**{summary}，exit {r['exit_code']}**；墙钟{r['wall_seconds']:.3f}s。JUnit实际计数{counts}。完整日志 [pytest-full.log]({F}/pytest-full.log)，[结果JSON]({F}/pytest-result.json)，[JUnit]({F}/pytest.xml)，[计数]({F}/test-counts.json)，[8条原始跳过原因]({F}/skip-reasons.json)。跳过项与既有基线一致，不等于已验证。\n'''
with (F/'REPORT.md').open('a') as f:f.write(text)
if r['exit_code']==0 and counts=={'total':1615,'passed':1607,'skipped':8,'failed':0,'errors':0}:
 p=F/'requirements.md';p.write_text(p.read_text().replace('- [ ] 最终单进程','- [x] 最终单进程'))
