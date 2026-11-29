# 中文维护说明：实现 finish 对应的产品渲染或验证职责；边界见下方模块说明。
from pathlib import Path
import time,json,xml.etree.ElementTree as ET
E=Path('docs/audit/last-70ab144').resolve();F=Path('docs/audit/last-20561b77b3').resolve()
while not (E/'pytest-result.json').exists():time.sleep(2)
r=json.loads((E/'pytest-result.json').read_text());cs=ET.parse(E/'pytest.xml').findall('.//testcase');skips=[{'name':c.get('name'),'reason':c.find('skipped').get('message')} for c in cs if c.find('skipped') is not None];fails=[c.get('name') for c in cs if c.find('failure') is not None or c.find('error') is not None];counts={'total':len(cs),'passed':len(cs)-len(skips)-len(fails),'skipped':len(skips),'failed':len(fails)}
(F/'test-counts.json').write_text(json.dumps(counts,indent=2));(F/'skip-reasons.json').write_text(json.dumps(skips,ensure_ascii=False,indent=2));summary=[s for s in (E/'pytest-full.log').read_text().splitlines() if ' passed' in s][-1]
with (F/'REPORT.md').open('a') as f:f.write(f'\n## 最终完整测试结果\n\n{summary}；exit {r["exit_code"]}；墙钟{r["wall_seconds"]:.3f}s。计数{counts}。完整日志[pytest-full.log]({E}/pytest-full.log)，[命令与环境]({E}/test-command.json)，[exit结果]({E}/pytest-result.json)，[JUnit]({E}/pytest.xml)。8条既有跳过原文见[skip-reasons.json]({F}/skip-reasons.json)，不计为已验证。新增3条=首启布局1+checkbox暗浅2；额外基线断言添加到原有两条inline测试，数量不变。\n')
print(summary,r,counts,flush=True)
