# 中文维护说明：实现 grid_report 对应的产品渲染或验证职责；边界见下方模块说明。
from pathlib import Path
import json,subprocess,shutil,hashlib
from PIL import Image,ImageChops,ImageDraw
O=Path('docs/audit/narrow-f447284');targets={1:[86,121,155,190,224],1.25:[108,151,194,238,280],1.5:[129,181,232,285,336]};data=[]
for f in sorted(O.glob('*.coverage.json')):
 d=json.loads(f.read_text());d['source']=str(f.resolve());d['target']=targets[d['scale']];d['matches']=[r['peak'] for r in d['rows']]==d['target'];data.append(d)
(O/'grid-candidates.json').write_text(json.dumps(data,indent=2))
lines=['# 表格网格统一规则：仍未闭环','', '生产viewport.py未修改。以下全部为本轮实际运行，不用旧图代替。\n', '|规则|倍率|主题|目标|实测|命中|','|---|---|---|---|---|---|']
for d in data:lines.append(f'|{d["rule"]}|{d["scale"]}|{d["theme"]}|{d["target"]}|{[r["peak"] for r in d["rows"]]}|{d["matches"]}|')
lines+=['','## 覆盖度采样与缺失条件','', '采样取x=590.4 CSS px，逐行保存原RGB、同页面透明边框RGB。覆盖度为dot(pixel-background,border-background)/dot(border-background,border-background)，避免暗色邻近背景被误选为边框。grid-reference-coverage.json是本轮真Electron原图与透明边框图；grid-candidates.json是本轮候选原始RGB。', '', '774帧（129相位×3倍率×2主题）重复扫描：公共主行命中相位仍为0.109375/0.125/0.140625/0.15625 CSS px。此结果证明这些主行并非物理不可达；不证明任一相位具有布局依据，亦不证明逐像素RGBA相等。固定加这些数违反任务约束，未合入。grid-phase-matrix.json保留每组全部通过样本，coverage-*.scan.json保留每帧原RGB。', '', '本轮新增规则矩阵：viewport原点floor/round/ceil、scroll content原点floor、viewport与content分别2×/4×纹理采样。floor保留1×和1.5×，1.25×第一/四条提前；round/ceil把部分错行推到下一行；content修第一/四条却让第二条晚1px；提高纹理采样没有统一命中。矩阵只排除这些实际路径，不声称穷尽全部架构。', '', '具体仍缺：将Chromium的绘制记录坐标、滚动裁剪层原点、独立合成层矩阵和覆盖度合成映射为Qt的同一栅格原点。LayerTree中边框CSS drawRect top为325/360/394/429/463，但根绘制层与独立content层使用不同平移。仅有逻辑bbox、DPR和rowHeight不能重建对应截图状态。layer-*.json保留本轮真实snapshotCommandLog和transform；control-layer-*记录仅改will-change时同DOM几何的不同合成状态。此条件尚未实现，所以结论是**未验证/未修复**，不是引擎残差或不可达。', '', '## 可复跑命令', '', '`GRID_RULE=floor QT_SCALE_FACTOR=1.25 python .tmp/narrow-f447284/grid_shots.py`（可替换floor/round/ceil/content/density2/density4/contentdensity2/contentdensity4）', '', '`QT_SCALE_FACTOR=1.25 python .tmp/narrow-f447284/coverage_shots.py`', '', '`AUDIT_DPI=1.25 python .tmp/narrow-f447284/borderless.py`、`AUDIT_DPI=1.25 python .tmp/narrow-f447284/layers.py`、`AUDIT_DPI=1.25 python .tmp/narrow-f447284/layer-matrix.py`', '', '此前真实失败路径未删除：docs/audit/grid-fc669d8/grid-open.md及其candidate/viewport/stroke图与LayerTree日志。这里只作为历史失败档案，不当本轮修后证据。']
(O/'grid-open.md').write_text('\n'.join(lines)+'\n')
S=O/'reproduce';S.mkdir(exist_ok=True)
for name in ['grid_probe.py','grid_shots.py','coverage_scan.py','coverage_shots.py','borderless.py','borderless.mjs','layers.py','layers.mjs','layer-matrix.py','layer-matrix.mjs','table_reference.py','table_reference.mjs','table_pages.py','table_before_replay.py','measure_tables.py','grid_report.py','full.py']:
 shutil.copyfile(Path('.tmp/narrow-f447284')/name,S/name)
