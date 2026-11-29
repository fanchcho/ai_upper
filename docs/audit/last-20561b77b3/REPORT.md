# 首启七角色与局部绘制差异交付

本轮开工HEAD70ab14488b6730b9be74f77cf16e7de4a18adb90，最终应用源码20561b77b38d161ec3ffc1845ebc320a8d6179db。分支develop，原版只读HEAD见[deva-head.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/deva-head.log)。真实开工log/status见[start.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/start.log)。原任务继续，已闭环入口、正文六块、关于配色、密钥、角色菜单、阴影未改。表格行距与inline宽度实现未改、不重跑其既有量化实验。AI_UPPER_HOME均/tmp，所有测试basetemp明确/tmp；其余脚本放工作区.tmp。未push/force/建分支/tag/改pin。

## 已修：七角色首启

原版当前源码取值：[redesign.css](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/redesign.css)3054–3070，inner max780、padding24/20、垂直居中；3081–3089 grid width100%、flex-wrap wrap、justify-content center、gap16；3090–3105 card width130、padding16/12、gap8、border1、radius12。宽度可用740，因此每行floor((740+16)/(130+16))=5。卡片没有固定150px高度，flex默认stretch取**每行**最大自然高；本夹具首行146，末行150。直接把所有卡片设150会违反原版真实DOM。

[Rail.tsx](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/Rail.tsx)1296–1326直接map personas；[personas.ts](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/personas.ts)219–228先按config.personas.order已列ID排序，其余name.localeCompare。QML首启展示改用已有_extension_personas规则，读取手动order并QCollator排序，不调用reorder、不写持久化、不改筛选/角色ID/点击创建会话行为。

修复[Main.qml](/home/agent/shared_workspace/pc/ai_upper/app/src/qml/Main.qml:1165)为逐行计算容量、每行最大自然高、每行居中；去掉总容器y的Math.round，直接保留CSS居中产生的分数坐标。没有219px补偿、没有改token/字号。相同公式适用于任意卡片数。提交 **1e4902a272a7acf009d3c43cd954b8525341c65d**。[commit-status.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/commit-status.log)提交后跟踪文件干净。

本轮重新真跑Electron/Xvfb，同七角色fixture、1280×820、DPR1，原版双主题DOM [deva-dark-quick-seven.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/deva-dark-quick-seven.json) / [deva-light-quick-seven.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/deva-light-quick-seven.json)。改前使用git show开工版本临时恢复后拍摄，再恢复修改；after图片含最终源码HEAD。没有用旧图冒充本轮。

| 角色 | 原版bbox x/y/w/h | 改前bbox | 改后bbox | 改后Δx/Δy/Δw/Δh |
|---|---|---|---|---|
| analyst | [461, 313.75, 130, 146] | [607.0, 311.5, 130.0, 150.0] | [461.0, 313.75, 130.0, 146.0] | [0.0, 0.0, 0.0, 0.0] |
| designer | [607, 313.75, 130, 146] | [753.0, 311.5, 130.0, 150.0] | [607.0, 313.75, 130.0, 146.0] | [0.0, 0.0, 0.0, 0.0] |
| Deva | [753, 313.75, 130, 146] | [461.0, 311.5, 130.0, 150.0] | [753.0, 313.75, 130.0, 146.0] | [0.0, 0.0, 0.0, 0.0] |
| reviewer | [899, 313.75, 130, 146] | [899.0, 311.5, 130.0, 150.0] | [899.0, 313.75, 130.0, 146.0] | [0.0, 0.0, 0.0, 0.0] |
| tester | [1045, 313.75, 130, 146] | [1045.0, 311.5, 130.0, 150.0] | [1045.0, 313.75, 130.0, 146.0] | [0.0, 0.0, 0.0, 0.0] |
| writer | [680, 475.75, 130, 150] | [461.0, 477.5, 130.0, 150.0] | [680.0, 475.75, 130.0, 150.0] | [0.0, 0.0, 0.0, 0.0] |
| 小码酱 | [826, 475.75, 130, 150] | [607.0, 477.5, 130.0, 150.0] | [826.0, 475.75, 130.0, 150.0] | [0.0, 0.0, 0.0, 0.0] |

暗浅结果相同，全部14张卡片bbox四项差值为0。网格外接框两端均[461,313.75,714,312]（右边1175，底625.75）；改前QML网格[461,311.5,714,316]。末行原先左偏219归零；首行+4高差归零；所有角色展示顺序一致。完整机器表[cards.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/cards.json)。

针对性测试[target-fixed.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/target-fixed.log) 51 passed/24.49s（既有shell测试+新增七卡片布局回归）；不改既有断言。最初/tmp basetemp父目录不存在导致22个setup错误、29 passed，原始[target.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/target.log)；创建临时父目录后原命令复跑通过。

## 已修：原生任务框路径和圆角

按真实Electron Chrome/130.0.6723.191对应Chromium版本源码取得路径，[reproduce/native_theme_base.cc](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/reproduce/native_theme_base.cc)：GetBorderRadiusForPart191–196 radius2；PaintCheckbox661–673顶点依13px方框比例(20%,50%)→(40%,70%)→(80%,20%)，线宽16%=2.08，默认butt cap/miter join；common background inset0.2，unchecked边线inset0.5但radius仍2；checked满13方框填充，不再先画一个内缩描边框。

来源下载命令/URL/结果[native-source-fetch.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/native-source-fetch.json)，官方源码：https://chromium.googlesource.com/chromium/src/+/130.0.6723.191/ui/native_theme/native_theme_base.cc 。首次GitHub源HTTP429，随后官方gitiles成功，未修改依赖。

[inline.py](/home/agent/shared_workspace/pc/ai_upper/app/src/markdown/inline.py:100)仅修改paint。提交 **9d7b101368d3fb7251ce33115411619d0f835968**，[task-commit-status.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/task-commit-status.log)。独立SVG oracle在旧实现2 failed，[task-before-test.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/task-before-test.log)；改后连同已有inline测试4 passed/11.47s，[task-target.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/task-target.log)。测试验证真实路径几何，不替代浏览器跨引擎对照。

| 紧框13×13 | 改前max/≥2 | 改后max/≥2 |
|---|---|---|
| 暗checked | 41 / 48 | 6 / 22 |
| 暗unchecked | 10 / 20 | 8 / 12 |
| 浅checked | 20 / 30 | 3 / 16 |
| 浅unchecked | 10 / 20 | 9 / 16 |

新真实原版会话与当前QML同状态拍摄，[task-metrics.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/task-metrics.json)。任务框尺寸13×13、x一致，布局y仍+0.378125；paint修复未改布局，不以坐标偏移消除此值。改前改后图[20561b77b3-body-dark-before-after.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/20561b77b3-body-dark-before-after.png) / [20561b77b3-body-light-before-after.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/20561b77b3-body-light-before-after.png)，各主题原版配对与紧框图同目录。

## 引擎实验与证据边界

[controls.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/controls.json)包含相同SVG path、QPainter路径、QFont/QRawFont同字形，phase0/0.5/1和scale1/2原始PNG与max/≥2/bbox。

- 同一勾形path经QSvgRenderer与QPainter，六种组合完全相同（max0/≥2=0）；浏览器SVG与QPainter仍max15–21、26–57像素≥2。输入几何/描边相同，证明这条控制路径有跨引擎栅格差，而非所有差异都靠换SVG路径可修。
- 同一DejaVu Sans、13px、Hg，QFont与QRawFont六种组合完全相同；浏览器Canvas对QFont在1x三个相位max1/≥2=0，2x三个相位max223/≥2=182。相同输入下缩放栅格/字体hinting路径差异仍存在。仅此同字体同字形控制样本判为引擎约束，不能把它外推成所有CJK fallback和所有复杂头像SVG已完全验证。
- 真实Electron disabled native checkbox额外做暗浅、checked/unchecked、0/0.5/1、1x/2x共24组；QML生产TaskCheckbox直接paint同状态对照，[native-metrics.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/native-metrics.json)与native-pair图片。同背景、1x整数相位的四种状态，控制图残差与真实正文紧框结果逐项相同：暗checked max6/22像素、暗unchecked max8/12、浅checked max3/16、浅unchecked max9/16。由此对本轮四种任务框的剩余形态差异可判为引擎栅格约束。原生控件在半像素相位有更大的取整差，不能用整体坐标硬补偿去配合某一个相位。

**仍未验证的边界明确保留**：任务框额外baseline冲突随后已修复，见下节；剩余与正文块共同的−0.171875px是既有布局量化，不做坐标补偿。Deva图标已另补真实SVG实验；所有头像SVG和混合CJK fallback墨迹仍不能从单个样本外推为全部“引擎约束”。本轮可修的路径/圆角/基线已经独立修复；已测同路径、同字体与图标的残差有引擎对照证据。没有宣称全应用所有文字与图标逐像素一致。

## 页面机器指标

同状态原版真实Electron/QML截图，未配准/缩放；max单通道RGB，≥2像素任一通道差≥2；bbox[x0,y0,x1,y1)。

| 页面 | 主题 | 阶段 | 最大差 | ≥2数/占比 | bbox | 图 |
|---|---|---|---:|---:|---|---|
| 七角色首启 | dark | before | 255 | 90008 / 8.5755% | [0, 12, 1269, 810] | [并排](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/20561b77b3-dark-before-pair.png) |
| 七角色首启 | dark | after | 230 | 17539 / 1.6710% | [0, 12, 1269, 810] | [并排](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/20561b77b3-dark-after-pair.png) |
| 七角色首启 | light | before | 255 | 89264 / 8.5046% | [0, 12, 1269, 810] | [并排](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/20561b77b3-light-before-pair.png) |
| 七角色首启 | light | after | 248 | 16816 / 1.6021% | [0, 12, 1269, 810] | [并排](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/20561b77b3-light-after-pair.png) |

## 验证与复跑

脚本全部归档[reproduce](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/reproduce)，核心命令：

```
python .tmp/last-70ab144/reference.py
python .tmp/last-70ab144/shots.py
python .tmp/last-70ab144/body-reference.py
python .tmp/last-70ab144/body-shots.py
python .tmp/last-70ab144/measure.py
python .tmp/last-70ab144/task-metrics.py
```

QML脚本内部调用仓库.venv/bin/python、显式/tmp AI_UPPER_HOME。绘制实验raster.py/native-qt.py使用仓库venv，QT_QPA_PLATFORM=offscreen、LD_LIBRARY_PATH=$PWD/.tmp/wm/usr/lib/aarch64-linux-gnu。Pillow统计使用已有系统Python，不改pin。原版控制实验只用于独立栅格实验，应用页面均真Electron，不造插件页harness。

第一次全量在发现可修checkbox路径后人工终止，exit−15、219.67s，[interrupted-pytest-result.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/interrupted-pytest-result.json)；这是未完成运行，不算passed也不算最终验证。源码9d7b101在基线定位修复前再次中止，pre-baseline-pytest-result.json保留exit−15；随后20561b77b3最终单进程完整重跑，真实命令见[test-command.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/test-command.json)。没有xdist/-k/ignore。基线1607+布局1+任务框暗浅2=1610，未改既有断言。

每项可独立`git revert 1e4902a272a7acf009d3c43cd954b8525341c65d`和`git revert 9d7b101368d3fb7251ce33115411619d0f835968`；未执行回滚。web入口未混入QML覆盖。

## 补充修复：任务框行内基线

提交20561b77b38d161ec3ffc1845ebc320a8d6179db。真实DOM baseline相对段落顶16、x-height8，checkbox top=16−4−6.5=5.5；旧实现保留half-leading小数得到6.05。控制30组line-height22/23.1/24/25.1/26×scale1/2×phase0/.5/1全部符合floor((lineHeight−ascent−descent)/2)+ascent。改为此规则，未减经验常数，未改字号token；既有断言未变，新增行顶5.5断言。task-baseline-tests2.log 4 passed/11.47s。原版实验linebox-control.json、checkbox-baseline.json均本轮真Electron。

修复后任务框Δy从+0.378125变为−0.171875，与正文块起点的既有量化偏差完全相同。表格/inline布局代码未动；新增paint与任务框自身y不参与文档流，因此不重跑已闭环量化实验。

## 补充实验：真实Deva图标与中英混排

complex-metrics.json及complex-pair系列包含生产assets/deva-icon.svg同一字节SVG，浏览器与QSvgRenderer在0/0.5/1相位、1x/2x绘制。1x max46/156/47、≥2像素214/488/213；2x max41、≥2像素409/408/407。图标输入完全相同仍有差异，该图标边缘判引擎栅格约束，不更改SVG形状去拟合某一相位。

中英混排Hg中文：QFont与从QTextLayout抽取glyphRuns后用QRawFont绘制六组完全相同；浏览器Canvas同字体族列表与Qt仍有差异（1x max220/221，2x max153）。这足以排除“换成QRawFont就消失”，浏览器CSS.getPlatformFontsForNode与Qt glyphRuns另外确认：Latin均DejaVu Sans，CJK均Noto Sans CJK SC（browser-font-identity.json / qt-font-identity.json）；Qt glyph IDs 43/74/9544/20036、fallback ascent16.234375均记录。此同字体同文本样本仍有跨引擎栅格/度量差，判引擎约束；没有用缺失CJK fallback的QRawFont样本冒充等价字形。此结论仅适用实际测试字体和字形，不声称任意字体和所有头像都已遍历。

## 正文绘制受影响页全图指标

| 页面 | 主题 | 阶段 | max | ≥2 / 占比 | bbox | 图 |
|---|---|---|---:|---:|---|---|
| 正文任务框 | dark | before | 230 | 42922 / 4.0894% | (0, 12, 1280, 810) | [图](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/20561b77b3-body-dark-before-pair.png) |
| 正文任务框 | dark | after | 230 | 42803 / 4.0780% | (0, 12, 1280, 810) | [图](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/20561b77b3-body-dark-after-pair.png) |
| 正文任务框 | light | before | 248 | 41962 / 3.9979% | (0, 12, 1280, 810) | [图](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/20561b77b3-body-light-before-pair.png) |
| 正文任务框 | light | after | 248 | 41845 / 3.9868% | (0, 12, 1280, 810) | [图](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/20561b77b3-body-light-after-pair.png) |

最终首启配对图人工复核仍看到头像内部（包括探出部分）存在可见差异，当前只核对卡片bbox和展示顺序，不把内部构图差异归为已验证AA。Avatar.qml:22–43使用Qt Image加载personaAvatar生成SVG；未完成全部角色生成SVG与原版DOM内部path/clip逐项等价性核对，因此头像内部保留“未验证”，证据即最终首启双主题配对图。

## 最终完整测试结果

1610 passed, 8 skipped in 686.67s (0:11:26)；exit 0；墙钟687.635s。计数{'total': 1618, 'passed': 1610, 'skipped': 8, 'failed': 0}。完整日志[pytest-full.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/pytest-full.log)，[命令与环境](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/test-command.json)，[exit结果](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/pytest-result.json)，[JUnit](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-70ab144/pytest.xml)。8条既有跳过原文见[skip-reasons.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/last-20561b77b3/skip-reasons.json)，不计为已验证。新增3条=首启布局1+checkbox暗浅2；额外基线断言添加到原有两条inline测试，数量不变。
