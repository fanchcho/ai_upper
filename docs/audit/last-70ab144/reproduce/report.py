# 中文维护说明：实现 report 对应的产品渲染或验证职责；边界见下方模块说明。
from pathlib import Path
import json
R=Path.cwd();E=R/'docs/audit/last-70ab144';F=R/'docs/audit/last-9d7b101368'
def l(n):return f'[{n}]({E/n})'
cards=json.loads((E/'cards.json').read_text());pages=json.loads((E/'pages.json').read_text())
s=f'''# 首启七角色与局部绘制差异交付

本轮开工HEAD70ab14488b6730b9be74f77cf16e7de4a18adb90，最终应用源码9d7b101368d3fb7251ce33115411619d0f835968。分支develop，原版只读HEAD见{l('deva-head.log')}。真实开工log/status见{l('start.log')}。原任务继续，已闭环入口、正文六块、关于配色、密钥、角色菜单、阴影未改。表格行距与inline宽度实现未改、不重跑其既有量化实验。AI_UPPER_HOME均/tmp，所有测试basetemp明确/tmp；其余脚本放工作区.tmp。未push/force/建分支/tag/改pin。

## 已修：七角色首启

原版当前源码取值：{l('redesign.css')}3054–3070，inner max780、padding24/20、垂直居中；3081–3089 grid width100%、flex-wrap wrap、justify-content center、gap16；3090–3105 card width130、padding16/12、gap8、border1、radius12。宽度可用740，因此每行floor((740+16)/(130+16))=5。卡片没有固定150px高度，flex默认stretch取**每行**最大自然高；本夹具首行146，末行150。直接把所有卡片设150会违反原版真实DOM。

{l('Rail.tsx')}1296–1326直接map personas；{l('personas.ts')}219–228先按config.personas.order已列ID排序，其余name.localeCompare。QML首启展示改用已有_extension_personas规则，读取手动order并QCollator排序，不调用reorder、不写持久化、不改筛选/角色ID/点击创建会话行为。

修复[Main.qml]({R}/app/src/qml/Main.qml:1165)为逐行计算容量、每行最大自然高、每行居中；去掉总容器y的Math.round，直接保留CSS居中产生的分数坐标。没有219px补偿、没有改token/字号。相同公式适用于任意卡片数。提交 **1e4902a272a7acf009d3c43cd954b8525341c65d**。{l('commit-status.log')}提交后跟踪文件干净。

本轮重新真跑Electron/Xvfb，同七角色fixture、1280×820、DPR1，原版双主题DOM {l('deva-dark-quick-seven.json')} / {l('deva-light-quick-seven.json')}。改前使用git show开工版本临时恢复后拍摄，再恢复修改；after图片含最终源码HEAD。没有用旧图冒充本轮。

| 角色 | 原版bbox x/y/w/h | 改前bbox | 改后bbox | 改后Δx/Δy/Δw/Δh |
|---|---|---|---|---|
'''
for a in [x for x in cards if x['theme']=='dark' and x['phase']=='after']:
 b=next(x for x in cards if x['theme']=='dark' and x['phase']=='before' and x['name']==a['name']);s+=f"| {a['name']} | {a['reference_bbox']} | {b['qml_bbox']} | {a['qml_bbox']} | {a['delta']} |\n"
s+=f'''
暗浅结果相同，全部14张卡片bbox四项差值为0。网格外接框两端均[461,313.75,714,312]（右边1175，底625.75）；改前QML网格[461,311.5,714,316]。末行原先左偏219归零；首行+4高差归零；所有角色展示顺序一致。完整机器表{l('cards.json')}。

针对性测试{l('target-fixed.log')} 51 passed/24.49s（既有shell测试+新增七卡片布局回归）；不改既有断言。最初/tmp basetemp父目录不存在导致22个setup错误、29 passed，原始{l('target.log')}；创建临时父目录后原命令复跑通过。

## 已修：原生任务框路径和圆角

按真实Electron Chrome/130.0.6723.191对应Chromium版本源码取得路径，{l('reproduce/native_theme_base.cc')}：GetBorderRadiusForPart191–196 radius2；PaintCheckbox661–673顶点依13px方框比例(20%,50%)→(40%,70%)→(80%,20%)，线宽16%=2.08，默认butt cap/miter join；common background inset0.2，unchecked边线inset0.5但radius仍2；checked满13方框填充，不再先画一个内缩描边框。

来源下载命令/URL/结果{l('native-source-fetch.json')}，官方源码：https://chromium.googlesource.com/chromium/src/+/130.0.6723.191/ui/native_theme/native_theme_base.cc 。首次GitHub源HTTP429，随后官方gitiles成功，未修改依赖。

[inline.py]({R}/app/src/markdown/inline.py:100)仅修改paint。提交 **9d7b101368d3fb7251ce33115411619d0f835968**，{l('task-commit-status.log')}。独立SVG oracle在旧实现2 failed，{l('task-before-test.log')}；改后连同已有inline测试4 passed/11.47s，{l('task-target.log')}。测试验证真实路径几何，不替代浏览器跨引擎对照。

| 紧框13×13 | 改前max/≥2 | 改后max/≥2 |
|---|---|---|
| 暗checked | 41 / 48 | 6 / 22 |
| 暗unchecked | 10 / 20 | 8 / 12 |
| 浅checked | 20 / 30 | 3 / 16 |
| 浅unchecked | 10 / 20 | 9 / 16 |

新真实原版会话与当前QML同状态拍摄，{l('task-metrics.json')}。任务框尺寸13×13、x一致，布局y仍+0.378125；paint修复未改布局，不以坐标偏移消除此值。改前改后图{l('9d7b101368-body-dark-before-after.png')} / {l('9d7b101368-body-light-before-after.png')}，各主题原版配对与紧框图同目录。

## 引擎实验与证据边界

{l('controls.json')}包含相同SVG path、QPainter路径、QFont/QRawFont同字形，phase0/0.5/1和scale1/2原始PNG与max/≥2/bbox。

- 同一勾形path经QSvgRenderer与QPainter，六种组合完全相同（max0/≥2=0）；浏览器SVG与QPainter仍max15–21、26–57像素≥2。输入几何/描边相同，证明这条控制路径有跨引擎栅格差，而非所有差异都靠换SVG路径可修。
- 同一DejaVu Sans、13px、Hg，QFont与QRawFont六种组合完全相同；浏览器Canvas对QFont在1x三个相位max1/≥2=0，2x三个相位max223/≥2=182。相同输入下缩放栅格/字体hinting路径差异仍存在。仅此同字体同字形控制样本判为引擎约束，不能把它外推成所有CJK fallback和所有复杂头像SVG已完全验证。
- 真实Electron disabled native checkbox额外做暗浅、checked/unchecked、0/0.5/1、1x/2x共24组；QML生产TaskCheckbox直接paint同状态对照，{l('native-metrics.json')}与native-pair图片。原生控件在半像素相位有更大的取整差，不能用整体坐标硬补偿去配合某一个相位。实现几何按Chromium源码修正后仍有栅格残差。

**仍未验证的边界明确保留**：任务框实际文档y+0.378125涉及CSS inline baseline与QTextLayout，以上单独控件实验不能证明该数值全部不可修；未给出完整CSS行盒跨引擎等价实验，因此不伪称其已闭环。复杂头像SVG、混合CJK fallback墨迹不能从Hg和单一path外推为全部“引擎约束”。本轮取得局部可复核结论，但不能诚实地把整个第2类无条件归为全修或全引擎约束。

## 页面机器指标

同状态原版真实Electron/QML截图，未配准/缩放；max单通道RGB，≥2像素任一通道差≥2；bbox[x0,y0,x1,y1)。

| 页面 | 主题 | 阶段 | 最大差 | ≥2数/占比 | bbox | 图 |
|---|---|---|---:|---:|---|---|
'''
for x in pages:s+=f"| 七角色首启 | {x['theme']} | {x['phase']} | {x['max']} | {x['ge2']} / {x['ratio']*100:.4f}% | {x['bbox']} | [并排]({x['pair']}) |\n"
s+=f'''
## 验证与复跑

脚本全部归档{l('reproduce')}，核心命令：

```
python .tmp/last-70ab144/reference.py
python .tmp/last-70ab144/shots.py
python .tmp/last-70ab144/body-reference.py
python .tmp/last-70ab144/body-shots.py
python .tmp/last-70ab144/measure.py
python .tmp/last-70ab144/task-metrics.py
```

QML脚本内部调用仓库.venv/bin/python、显式/tmp AI_UPPER_HOME。绘制实验raster.py/native-qt.py使用仓库venv，QT_QPA_PLATFORM=offscreen、LD_LIBRARY_PATH=$PWD/.tmp/wm/usr/lib/aarch64-linux-gnu。Pillow统计使用已有系统Python，不改pin。原版控制实验只用于独立栅格实验，应用页面均真Electron，不造插件页harness。

第一次全量在发现可修checkbox路径后人工终止，exit−15、219.67s，{l('interrupted-pytest-result.json')}；这是未完成运行，不算passed也不算最终验证。源码9d7b101最终单进程完整重跑，真实命令见{l('test-command.json')}。没有xdist/-k/ignore。基线1607+布局1+任务框暗浅2=1610，未改既有断言。

每项可独立`git revert 1e4902a272a7acf009d3c43cd954b8525341c65d`和`git revert 9d7b101368d3fb7251ce33115411619d0f835968`；未执行回滚。web入口未混入QML覆盖。
'''
(F/'REPORT.md').write_text(s)
(F/'open-findings.md').write_text('任务框实际文档y+0.378125及复杂头像SVG/CJK fallback墨迹尚未全部闭环；控制实验只对已测同path/Hg样本支持引擎约束。七角色bbox、末行居中、逐行高度和展示顺序已归零；原生checkbox路径已按真实源码修复。详情见REPORT。\n')
