# 七角色首启头像逐角色审计

基线 `8e3ea9f20df423b06519b55b76ea292d090da5f5`；实现提交 `deb9cd11236196aac63428e769118cdf7f47000f`；分支 `develop`。本轮只核对七角色头像内部构图。原版实际运行 HEAD `63e5e18eee900f4b78dc91329dc78689376e3af8`，Electron 33.4.11 / Chromium 130.0.6723.191。

## 结论与边界

七角色 × 暗浅两主题均完成核对。**已修**：QtSvg 忽略 clipPath 导致身体越界，以及固定 48×48 图片边界截掉头顶配件。共用一个头像绘制路径修复，未改卡片布局/排序、token、字号、既有断言或已闭环正文实现。所有头像容器与卡片 bbox 的 Δx/Δy/Δw/Δh 仍为 0。

**引擎栅格约束，仅限本轮实测样本**：修复后图源路径、填色、transform、viewBox、名义几何一致，仍有像素残差。下文用相同 SVG 字节的 Qt/浏览器控制、实际页面相位、绝对位置重放逐项界定；不声称像素完全一致，也不把错误裁剪归入抗锯齿。

**未验证**：本轮要求的 14 个角色/主题样本没有缺失。其它角色 spec、上传图片、GPU 后端、其它 OS 和真正的高 DPI 显示器不在本轮结论内；2x 实验是同几何双倍栅格尺寸，不是其它设备的验收。Web 入口本轮未改、未计入 QML 页面结论。

## 原版真实取值与根因

- [redesign.css:1015–1036](/home/agent/shared_workspace/deva/apps/desktop/src/renderer/src/redesign/redesign.css)：头像外层不做圆形裁剪；`.cf-ava` 定位框与 `.cf-ava__face` 尺寸相同。真实 DOM 的 avatar、face、svg 均 `overflow:visible`、`border-radius:0px`，容器 **48×48**。圆底来自 SVG，半径 **24px**，不是 CSS radius。
- [app.css:1881](/home/agent/shared_workspace/deva/apps/desktop/src/renderer/src/styles/app.css)：`.hm-ava { overflow: visible }`。[humation.tsx:501、817–864](/home/agent/shared_workspace/deva/apps/desktop/src/renderer/src/components/humation.tsx)：POP_BOX `{x:4,y:12,s:72}`；body 用 shape clip；head 用同形状加矩形 `x=-56,y=-68,width=192,height=116` 的并集。
- 真实 viewBox 为 `4 12 72 72`，内部缩放 `48/72 = 2/3`，相对头像左上角的 SVG 原点位移为 `(-8/3,-8)` px。两端所有角色相同；新增画布不改变此矩阵。
- [source-values.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/source-values.json) 逐角色比较可见 path 的 d/fill/祖先 transform：14/14 完全相同。[source-comparison.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/source-comparison.json) 保留原始 clip 表达差异：原版两个 clip 子元素，生成器为相同轮廓的复合 path；其浏览器差异另列，不掩盖。
- 最小 [clip-control.svg](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/clip-control.svg) 在 QtSvg 有效加载后，左上角仍是 `[255,0,0,255]`（应透明）。[clip-control.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/clip-control.json) / [clip-control-qt.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/clip-control-qt.png) / [clip-control-browser.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/clip-control-browser.png)。真实错误在 SVG clip 支持与图片边界，不在角色选择或缩放。

修复通过 SVG 原有 clip 子图生成 alpha mask，用 DestinationIn 合成。画布边界取每层真实 bounds 与 clip bounds 的交集，再合并并向整像素外扩。Image 在该画布原点显示；原 48×48 Avatar Item 不变。这里的 x/y 是 SVG 原点转换和绘制边界，不是按截图误差添加补偿。

实现：[avatar_render.py](/home/agent/shared_workspace/pc/ai_upper/app/src/mvvm/services/avatar_render.py)、[humation.py](/home/agent/shared_workspace/pc/ai_upper/app/src/mvvm/services/humation.py)、[Avatar.qml](/home/agent/shared_workspace/pc/ai_upper/app/src/qml/Avatar.qml)、[qml_shell.py](/home/agent/shared_workspace/pc/ai_upper/app/src/qml_shell.py)。新增 [test_avatar_render.py](/home/agent/shared_workspace/pc/ai_upper/app/tests/test_avatar_render.py)（1 个合成 SVG 裁剪/探出测试 + 7 个真实 seed 参数用例）。Compact 头像、上传图和 user 静态 SVG 的既有路径保持不变。

## 几何与裁剪逐角色表

下表两主题相同。bbox 为 x/y/w/h；paint canvas 是实现生成的透明画布，不能当作头像容器 bbox。容器、人物路径变换与卡片前后均未位移。

| 角色 | 头像容器 bbox（原版=改前=改后） | 容器 bbox 差 | 改后画布相对 Avatar 的 x/y/w/h | 内部缩放/位移差 | clip 判定 |
|---|---|---|---|---|---|
| analyst | 502 / 330.75 / 48 / 48 | 0/0/0/0 | -1 / -5 / 50 / 53 | 0 / (0,0) | **已修**：上方可探出，身体按原 shape 裁剪 |
| designer | 648 / 330.75 / 48 / 48 | 0/0/0/0 | -1 / -1 / 50 / 49 | 0 / (0,0) | **已修**：上方可探出，身体按原 shape 裁剪 |
| general | 794 / 330.75 / 48 / 48 | 0/0/0/0 | -1 / -4 / 50 / 52 | 0 / (0,0) | **已修**：上方可探出，身体按原 shape 裁剪 |
| reviewer | 940 / 330.75 / 48 / 48 | 0/0/0/0 | -1 / -8 / 50 / 56 | 0 / (0,0) | **已修**：上方可探出，身体按原 shape 裁剪 |
| tester | 1086 / 330.75 / 48 / 48 | 0/0/0/0 | -1 / -4 / 50 / 52 | 0 / (0,0) | **已修**：上方可探出，身体按原 shape 裁剪 |
| writer | 721 / 492.75 / 48 / 48 | 0/0/0/0 | -1 / -3 / 50 / 51 | 0 / (0,0) | **已修**：上方可探出，身体按原 shape 裁剪 |
| xiaomajiang | 867 / 492.75 / 48 / 48 | 0/0/0/0 | -1 / -4 / 50 / 52 | 0 / (0,0) | **已修**：上方可探出，身体按原 shape 裁剪 |

每个头像父级 QML clip 值和原版 overflow/radius 详见 [avatar-metrics.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/avatar-metrics.json)；所有 Avatar 自身未开启 clip，卡片/Avatar 的布局数据取自当前真实窗口。新增画布上边缘范围来自每个 seed 的真实 path bounds。

## 逐角色、逐主题实拍指标

统一 ROI 为头像名义容器左右各加 8px、上加 12px、下加 4px，并按原页面坐标向整数取整，大小 **64×65 = 4160 px**，包括全部探出内容。绝不按内容注册或补偿位置。≥2：任一 RGB 通道绝对差≥2；bbox 是阈值掩码在 ROI 内的半开区间 `[x0,y0,x1,y1)`；绝对 ROI 坐标在 JSON。全部并排图左为真实 Electron、右为真实 QML。

| 角色 | 主题 | bbox 差 | ≥2 像素数/占比：改前 → 改后 | 最大色差：前→后 | 差异 bbox：改后 | 判定 | 改前 / 改后 |
|---|---|---|---|---|---|---|---|
| analyst | dark | 0/0/0/0 | 641 / 15.4087% → 611 / 14.6875% | 218 → 55 | [8, 8, 56, 61] | **已修**（裁剪/探出）；余差见同输入约束表 | [前](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pair-8e3ea9f20d-dark-analyst.png) / [后](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pair-deb9cd1123-dark-analyst.png) |
| designer | dark | 0/0/0/0 | 758 / 18.2212% → 720 / 17.3077% | 218 → 64 | [8, 12, 56, 61] | **已修**（裁剪/探出）；余差见同输入约束表 | [前](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pair-8e3ea9f20d-dark-designer.png) / [后](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pair-deb9cd1123-dark-designer.png) |
| general | dark | 0/0/0/0 | 696 / 16.7308% → 647 / 15.5529% | 218 → 56 | [8, 9, 56, 61] | **已修**（裁剪/探出）；余差见同输入约束表 | [前](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pair-8e3ea9f20d-dark-general.png) / [后](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pair-deb9cd1123-dark-general.png) |
| reviewer | dark | 0/0/0/0 | 698 / 16.7788% → 654 / 15.7212% | 218 → 73 | [8, 5, 56, 61] | **已修**（裁剪/探出）；余差见同输入约束表 | [前](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pair-8e3ea9f20d-dark-reviewer.png) / [后](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pair-deb9cd1123-dark-reviewer.png) |
| tester | dark | 0/0/0/0 | 728 / 17.5000% → 674 / 16.2019% | 218 → 56 | [8, 9, 56, 61] | **已修**（裁剪/探出）；余差见同输入约束表 | [前](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pair-8e3ea9f20d-dark-tester.png) / [后](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pair-deb9cd1123-dark-tester.png) |
| writer | dark | 0/0/0/0 | 689 / 16.5625% → 645 / 15.5048% | 205 → 44 | [8, 10, 56, 61] | **已修**（裁剪/探出）；余差见同输入约束表 | [前](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pair-8e3ea9f20d-dark-writer.png) / [后](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pair-deb9cd1123-dark-writer.png) |
| xiaomajiang | dark | 0/0/0/0 | 677 / 16.2740% → 643 / 15.4567% | 205 → 45 | [8, 9, 56, 61] | **已修**（裁剪/探出）；余差见同输入约束表 | [前](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pair-8e3ea9f20d-dark-xiaomajiang.png) / [后](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pair-deb9cd1123-dark-xiaomajiang.png) |
| analyst | light | 0/0/0/0 | 673 / 16.1779% → 653 / 15.6971% | 248 → 70 | [8, 8, 56, 61] | **已修**（裁剪/探出）；余差见同输入约束表 | [前](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pair-8e3ea9f20d-light-analyst.png) / [后](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pair-deb9cd1123-light-analyst.png) |
| designer | light | 0/0/0/0 | 767 / 18.4375% → 733 / 17.6202% | 247 → 78 | [8, 12, 56, 61] | **已修**（裁剪/探出）；余差见同输入约束表 | [前](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pair-8e3ea9f20d-light-designer.png) / [后](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pair-deb9cd1123-light-designer.png) |
| general | light | 0/0/0/0 | 702 / 16.8750% → 666 / 16.0096% | 248 → 59 | [8, 9, 56, 61] | **已修**（裁剪/探出）；余差见同输入约束表 | [前](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pair-8e3ea9f20d-light-general.png) / [后](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pair-deb9cd1123-light-general.png) |
| reviewer | light | 0/0/0/0 | 677 / 16.2740% → 641 / 15.4087% | 248 → 73 | [8, 5, 56, 61] | **已修**（裁剪/探出）；余差见同输入约束表 | [前](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pair-8e3ea9f20d-light-reviewer.png) / [后](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pair-deb9cd1123-light-reviewer.png) |
| tester | light | 0/0/0/0 | 735 / 17.6683% → 691 / 16.6106% | 247 → 48 | [8, 9, 56, 61] | **已修**（裁剪/探出）；余差见同输入约束表 | [前](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pair-8e3ea9f20d-light-tester.png) / [后](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pair-deb9cd1123-light-tester.png) |
| writer | light | 0/0/0/0 | 701 / 16.8510% → 661 / 15.8894% | 248 → 59 | [8, 10, 56, 61] | **已修**（裁剪/探出）；余差见同输入约束表 | [前](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pair-8e3ea9f20d-light-writer.png) / [后](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pair-deb9cd1123-light-writer.png) |
| xiaomajiang | light | 0/0/0/0 | 692 / 16.6346% → 657 / 15.7933% | 248 → 94 | [8, 9, 56, 61] | **已修**（裁剪/探出）；余差见同输入约束表 | [前](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pair-8e3ea9f20d-light-xiaomajiang.png) / [后](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pair-deb9cd1123-light-xiaomajiang.png) |

全页配对：[dark](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pair-deb9cd1123-dark-quick-seven.png)；[light](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pair-deb9cd1123-light-quick-seven.png)。原版本轮先后两次真跑的 14 个头像裁片逐像素一致，见 [original-repeat.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/original-repeat.json)。两次截图均为本轮新拍，第一次以基线 HEAD 标记，第二次以修复 HEAD 标记。

## 同 SVG 字节控制实验与残差边界

Qt 端走本次实际绘制函数 → QML Image（smooth/mipmap 与产品一致）；浏览器端在真实 Electron 中插入同一份 SVG 字节。控制画布不是原版页面基准；页面基准始终来自原版应用。每个输入 SHA256、背景 RGB、size、phase、图片路径记录于 [matrix.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/controls/matrix.json)。暗色背景 `(37,37,40)`，浅色取当次 DOM computed background。

矩阵：7 角色 × 2 主题 × 2 倍率 × 4 相位（0、0.5、1、0.75）= **112 组**。其中要求的 0/0.5/1 共 84 组，0.75 为追加样本。另 14 组 x=0/y=.75 的页面相位重放，以及 28 张原页面绝对位置的 generated/original SVG 控制。2x 为 avatar 96px、画布160px；1x 为 avatar48px、画布80px。

下表每格为「≥2像素数 / 最大色差」，分母 1x 为6400，2x 为25600。每张图的占比、bbox 及并排路径都在 [results.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/controls/results.json)。此处只判定这些已测头像及相位的 QtSvg/QtQuick/Chromium 栅格约束。

| 角色 | 主题 | 1x/0 | 1x/.5 | 1x/1 | 2x/0 | 2x/.5 | 2x/1 | 判定 |
|---|---|---|---|---|---|---|---|---|
| analyst | dark | 608 / 55 | 608 / 55 | 608 / 55 | 1252 / 63 | 1252 / 63 | 1252 / 63 | **引擎栅格约束**（仅这些同输入样本） |
| designer | dark | 720 / 64 | 720 / 64 | 720 / 64 | 1641 / 74 | 1641 / 74 | 1641 / 74 | **引擎栅格约束**（仅这些同输入样本） |
| general | dark | 646 / 56 | 646 / 56 | 646 / 56 | 1385 / 62 | 1385 / 62 | 1385 / 62 | **引擎栅格约束**（仅这些同输入样本） |
| reviewer | dark | 654 / 73 | 654 / 73 | 654 / 73 | 1428 / 62 | 1428 / 62 | 1428 / 62 | **引擎栅格约束**（仅这些同输入样本） |
| tester | dark | 674 / 56 | 674 / 56 | 674 / 56 | 1481 / 70 | 1481 / 70 | 1481 / 70 | **引擎栅格约束**（仅这些同输入样本） |
| writer | dark | 615 / 44 | 615 / 44 | 615 / 44 | 1255 / 68 | 1255 / 68 | 1255 / 68 | **引擎栅格约束**（仅这些同输入样本） |
| xiaomajiang | dark | 640 / 45 | 640 / 45 | 640 / 45 | 1272 / 54 | 1272 / 54 | 1272 / 54 | **引擎栅格约束**（仅这些同输入样本） |
| analyst | light | 653 / 70 | 653 / 70 | 653 / 70 | 1361 / 68 | 1361 / 68 | 1361 / 68 | **引擎栅格约束**（仅这些同输入样本） |
| designer | light | 733 / 78 | 733 / 78 | 733 / 78 | 1634 / 74 | 1634 / 74 | 1634 / 74 | **引擎栅格约束**（仅这些同输入样本） |
| general | light | 666 / 59 | 666 / 59 | 666 / 59 | 1418 / 80 | 1418 / 80 | 1418 / 80 | **引擎栅格约束**（仅这些同输入样本） |
| reviewer | light | 641 / 73 | 641 / 73 | 641 / 73 | 1338 / 76 | 1338 / 76 | 1338 / 76 | **引擎栅格约束**（仅这些同输入样本） |
| tester | light | 691 / 48 | 691 / 48 | 691 / 48 | 1505 / 70 | 1505 / 70 | 1505 / 70 | **引擎栅格约束**（仅这些同输入样本） |
| writer | light | 636 / 59 | 636 / 59 | 636 / 59 | 1285 / 79 | 1285 / 79 | 1285 / 79 | **引擎栅格约束**（仅这些同输入样本） |
| xiaomajiang | light | 654 / 94 | 654 / 94 | 654 / 94 | 1308 / 68 | 1308 / 68 | 1308 / 68 | **引擎栅格约束**（仅这些同输入样本） |

页面相位重放的 Qt 端与真实 QML 头像 ROI **14/14 完全零差**，见 [page-results.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/controls/page-results.json)。绝对位置重放进一步排除了小画布局部坐标造成的浏览器差异，见 [absolute-results.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/controls/absolute-results.json)：

| 角色 | 主题 | 同输入绝对位置 Qt/浏览器 ≥2数 / 最大差 | 原版 SVG 重放 vs 原版页面 ≥2数 / 最大差（ROI） | 并排图 |
|---|---|---|---|---|
| analyst | dark | 611 / 55 | 0 / 0 | [控制配对](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/controls/pair-absolute-dark-analyst.png) |
| designer | dark | 720 / 64 | 0 / 0 | [控制配对](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/controls/pair-absolute-dark-designer.png) |
| general | dark | 647 / 56 | 0 / 0 | [控制配对](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/controls/pair-absolute-dark-general.png) |
| reviewer | dark | 659 / 73 | 12 / 12 | [控制配对](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/controls/pair-absolute-dark-reviewer.png) |
| tester | dark | 674 / 56 | 0 / 0 | [控制配对](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/controls/pair-absolute-dark-tester.png) |
| writer | dark | 645 / 44 | 0 / 0 | [控制配对](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/controls/pair-absolute-dark-writer.png) |
| xiaomajiang | dark | 643 / 45 | 0 / 0 | [控制配对](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/controls/pair-absolute-dark-xiaomajiang.png) |
| analyst | light | 653 / 70 | 0 / 0 | [控制配对](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/controls/pair-absolute-light-analyst.png) |
| designer | light | 733 / 78 | 0 / 0 | [控制配对](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/controls/pair-absolute-light-designer.png) |
| general | light | 666 / 59 | 0 / 0 | [控制配对](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/controls/pair-absolute-light-general.png) |
| reviewer | light | 642 / 73 | 14 / 27 | [控制配对](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/controls/pair-absolute-light-reviewer.png) |
| tester | light | 691 / 48 | 0 / 0 | [控制配对](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/controls/pair-absolute-light-tester.png) |
| writer | light | 661 / 59 | 0 / 0 | [控制配对](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/controls/pair-absolute-light-writer.png) |
| xiaomajiang | light | 657 / 94 | 0 / 0 | [控制配对](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/controls/pair-absolute-light-xiaomajiang.png) |

两处例外明确保留：

- analyst：原版 head clip 的 path+rect 与生成器等价复合 path 在同一浏览器的实际绝对位置产生 **2px** 阈值差（暗色最大2，浅色最大5）。path 数字、形状并集、坐标均相同，差异集中在右下裁边；这属于本次等价几何表达的栅格样本结果，不计为错图/错缩放。详见 [source-equivalence.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/controls/source-equivalence.json)。
- reviewer：将原版同一 SVG 字节单独放到相同绝对位置，花朵区域仍与原页面有暗色 **12px/max12**、浅色 **14px/max27** 差异；原版页面重复启动截图却是零差。说明此样本对浏览器绘制上下文敏感，不能用小画布控制声称原页面逐像素等同。这里保留原始差值，约束结论仅覆盖该重放实验。


### 内部矢量相位补充实验

外层 Image 的分数坐标可能在软件绘制时取整，因此另跑 84 组把相位直接写入 SVG viewBox 的控制。每份修改后的 SVG 字节由 Qt 与浏览器共同读取，并记录 SHA256；这只是控制输入，不改产品 SVG。1x 的 0.5px 确实改变残差，排除只移动整数栅格的空实验。2x 的 0.5 CSS px 刚好成为一个物理像素。原始矩阵 [matrix-vector.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/controls/matrix-vector.json)，完整统计/配对路径 [vector-results.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/controls/vector-results.json)。

| 角色 | 主题 | 1x/0 | 1x/.5 | 1x/1 | 2x/0 | 2x/.5 | 2x/1 |
|---|---|---|---|---|---|---|---|
| analyst | dark | 608 / 55 | 600 / 68 | 608 / 55 | 1252 / 63 | 1252 / 63 | 1252 / 63 |
| designer | dark | 720 / 64 | 743 / 69 | 720 / 64 | 1641 / 74 | 1641 / 74 | 1641 / 74 |
| general | dark | 646 / 56 | 639 / 53 | 646 / 56 | 1385 / 62 | 1385 / 62 | 1385 / 62 |
| reviewer | dark | 654 / 73 | 649 / 71 | 654 / 73 | 1428 / 62 | 1428 / 62 | 1428 / 62 |
| tester | dark | 674 / 56 | 666 / 53 | 674 / 56 | 1481 / 70 | 1481 / 70 | 1481 / 70 |
| writer | dark | 615 / 44 | 632 / 49 | 615 / 44 | 1255 / 68 | 1255 / 68 | 1255 / 68 |
| xiaomajiang | dark | 640 / 45 | 627 / 47 | 640 / 45 | 1272 / 54 | 1272 / 54 | 1272 / 54 |
| analyst | light | 653 / 70 | 646 / 68 | 653 / 70 | 1361 / 68 | 1361 / 68 | 1361 / 68 |
| designer | light | 733 / 78 | 741 / 83 | 733 / 78 | 1634 / 74 | 1634 / 74 | 1634 / 74 |
| general | light | 666 / 59 | 661 / 53 | 666 / 59 | 1418 / 80 | 1418 / 80 | 1418 / 80 |
| reviewer | light | 641 / 73 | 611 / 71 | 641 / 73 | 1338 / 76 | 1338 / 76 | 1338 / 76 |
| tester | light | 691 / 48 | 685 / 53 | 691 / 48 | 1505 / 70 | 1505 / 70 | 1505 / 70 |
| writer | light | 635 / 59 | 651 / 49 | 635 / 59 | 1285 / 79 | 1285 / 79 | 1285 / 79 |
| xiaomajiang | light | 654 / 94 | 640 / 127 | 654 / 94 | 1308 / 68 | 1308 / 68 | 1308 / 68 |

判定：**引擎栅格约束**，只覆盖矩阵实测样本。0/0.5/1 相位都存在余差，不能通过坐标补偿把这些样本的跨引擎差异消除。未将该结论外推到未测头像。

复跑：

```bash
AI_UPPER_HOME=/tmp/ai-upper-avatar-home TMPDIR="$PWD/.tmp/avatar-8e3ea9f" QT_QPA_PLATFORM=offscreen LD_LIBRARY_PATH="$PWD/.tmp/wm/usr/lib/aarch64-linux-gnu" .venv/bin/python .tmp/avatar-8e3ea9f/vector_qt.py
python .tmp/avatar-8e3ea9f/controls_reference.py matrix-vector.json
python .tmp/avatar-8e3ea9f/vector_measure.py
```

探针边界：ElementTree 默认 ns0:svg 前缀不能作为 HTML innerHTML 的 SVG 根；探针已用默认 SVG namespace 序列化，并重新完整运行84组。最终统计不包含该失败尝试。

## 验证、提交及复现

实现 commit：`deb9cd11236196aac63428e769118cdf7f47000f`。提交时跟踪文件干净（仅本轮及历史审计目录未跟踪），证据 [commit-status.txt](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/commit-status.txt)。回滚实现：

```bash
git revert deb9cd11236196aac63428e769118cdf7f47000f
```

针对性命令（修复提交重新执行）：

```bash
python .tmp/avatar-8e3ea9f/targeted.py
```

[targeted.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/targeted.log)：10 passed / 0 failed，7.78s，exit 0；[targeted-result.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/targeted-result.json) 保存 HEAD/命令/环境/墙钟耗时。新增8个测试，既有测试断言未改。

收尾全量入口由 pytest.ini `testpaths=app/tests` 确认，单进程，不使用 -k/--ignore/xdist：

```bash
python .tmp/avatar-8e3ea9f/full.py
```

实际 pytest 完整参数、HEAD、环境见 [test-command.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/test-command.json)。所有应用与测试 AI_UPPER_HOME 都在 /tmp；临时脚本/浏览器profile/TMPDIR 均在工作区 .tmp。原版只读启动现有 Electron 构建，不构建、不改源码，不使用 Chromium 桩生成页面图。

全量：**1618 passed / 8 skipped / 0 failed / 0 errors**，pytest 687.83s，墙钟 688.755s，exit 0。基线1610通过，本次新增8用例，实际总数1618；未删除/排除/放宽测试。

[pytest-full.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pytest-full.log)；[pytest-result.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pytest-result.json)；[pytest.xml](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/pytest.xml)

复现实拍与控制的实际入口：

```bash
python .tmp/avatar-8e3ea9f/shots.py
python .tmp/avatar-8e3ea9f/reference.py
AI_UPPER_HOME=/tmp/ai-upper-avatar-home TMPDIR="$PWD/.tmp/avatar-8e3ea9f" QT_QPA_PLATFORM=offscreen QT_QUICK_BACKEND=software LD_LIBRARY_PATH="$PWD/.tmp/wm/usr/lib/aarch64-linux-gnu" .venv/bin/python .tmp/avatar-8e3ea9f/controls_qt.py
python .tmp/avatar-8e3ea9f/controls_reference.py
AI_UPPER_HOME=/tmp/ai-upper-avatar-home TMPDIR="$PWD/.tmp/avatar-8e3ea9f" QT_QPA_PLATFORM=offscreen QT_QUICK_BACKEND=software LD_LIBRARY_PATH="$PWD/.tmp/wm/usr/lib/aarch64-linux-gnu" .venv/bin/python .tmp/avatar-8e3ea9f/controls_qt.py --page
python .tmp/avatar-8e3ea9f/controls_reference.py matrix-page.json
python .tmp/avatar-8e3ea9f/absolute_reference.py
python .tmp/avatar-8e3ea9f/measure.py
python .tmp/avatar-8e3ea9f/page_controls_measure.py
python .tmp/avatar-8e3ea9f/absolute_measure.py
```

脚本归档在 [reproduce](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/reproduce)，运行目录为仓库根。夹具绝对路径与重新计算的14/14哈希在 [fixture-integrity.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/fixture-integrity.json)；真实 Electron 入口、Xvfb参数、独立用户数据目录由 reproduce/reference.py 固定。控制图与真实页面图前缀分开，绝不混计。原版磁盘状态与构建哈希前后比较在 [deva-readonly-check.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/deva-readonly-check.json)。

环境/探针修正：首次探针命名 inspect.py 遮蔽 Python 标准库，已改为 probe_qml.py；首次针对性命令猜错文件名未收集测试，随后从磁盘定位 test_qml_quick_start_wrap.py 并真实执行。Qt 控制探针补导入 QtQuick 以取得 QQuickWindow，测量用宿主 Pillow（项目 venv 无 Pillow）；均未改依赖 pin。报告仅引用最终成功采集和验证结果。

8 个 skipped 沿用既有平台/环境条件：Windows 2项、显式开启的构建 E2E 2项、缺少 Studio 应用内宿主接口4项。原始原因见 [skip-reasons.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/avatar-8e3ea9f/skip-reasons.json)。全量控制台耗时与 JUnit suite 计时略有差别，两者和进程墙钟分别保存在结果 JSON。
