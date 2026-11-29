# 四项绘制差异复核：未完成生产修复

本轮源码 HEAD 49051cf2e4f36e2466628e2b7e84dc2e16ffae31，develop。**四项均未闭环**。本轮完成真实 Electron/QML 双主题与 DPI 重拍、布局/字体/任务框/阴影控制实验；未修改生产实现，未生成修复 commit。不能把以下实验作为“不可解决”的证明，更不能以引擎残差结案。

## 目标、现状、交付缺口

| 项目 | 目标 | 改前新实测 | 改后 | 缺口 |
|---|---|---|---|---|
| 表格 | 行增量34.4375，文字基线及网格线按原版 | 行增量34 | 未改 | 固定块+对象实验可保留小数；尚未接入真实表格列宽、文字基线、选区及分块文档路径 |
| 行内代码 | README.md宽73.984375，x499，y129.921875 | 宽71.484375，x499.015625，y131.8125 | 未改 | 需解决字体单位advance到Qt文字布局、padding、基线的整体路径，不能只扩大背景盒 |
| 任务框 | bbox [513,413.296875,13,13]（首框） | [513,413.125,13,13] | 未改 | 上游文档块原点偏差与NativeTheme半像素相位尚未共同消除 |
| 阴影 | 两主题各0/.5/1相位尾差0 | 浅色max1，暗色max2 | 未改 | Canvas核/alpha量化和画布裁边需替换或匹配，当前参数候选均未归零 |

原版是本轮真实 Electron 运行，分辨率1280×820，鼠标移开，夹具沿用真实会话。控制实验另外修改独立运行的 Electron DOM，仅作为独立控制，不当作原版应用页面。原版文件只读；应用/测试 AI_UPPER_HOME 均 /tmp；脚本/TMPDIR在本仓库.tmp。没有改依赖pin、push、force、分支/tag或既有测试断言。

## 真实页面证据

[page-metrics.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/four-49051cf/page-metrics.json)；[pair-49051cf2e4-dark.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/four-49051cf/pair-49051cf2e4-dark.png)；[pair-49051cf2e4-light.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/four-49051cf/pair-49051cf2e4-light.png)。原版页面截图SHA256见 [reference-sha256.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/four-49051cf/reference-sha256.json)。没有改后图；不得将当前图标为改后。

| 主题 | 类型 | 序号 | 原版 x/y/w/h | 当前 x/y/w/h | 差 |
|---|---|---|---|---|---|
| dark | CODE | 0 | [499, 129.921875, 73.984375, 18] | [499.015625, 131.8125, 71.484375, 18.0] | [0.015625, 1.890625, -2.5, 0.0] |
| dark | CODE | 1 | [499, 164.359375, 39.546875, 18] | [499.015625, 165.8125, 38.4375, 18.0] | [0.015625, 1.453125, -1.109375, 0.0] |
| dark | CODE | 2 | [499, 198.796875, 94.640625, 18] | [499.015625, 199.8125, 91.3125, 18.0] | [0.015625, 1.015625, -3.328125, 0.0] |
| dark | INPUT | 0 | [513, 413.296875, 13, 13] | [513.0, 413.125, 13.0, 13.0] | [0.0, -0.171875, 0.0, 0.0] |
| dark | INPUT | 1 | [513, 438.390625, 13, 13] | [513.0, 438.21875, 13.0, 13.0] | [0.0, -0.171875, 0.0, 0.0] |
| light | CODE | 0 | [499, 129.921875, 73.984375, 18] | [499.015625, 131.8125, 71.484375, 18.0] | [0.015625, 1.890625, -2.5, 0.0] |
| light | CODE | 1 | [499, 164.359375, 39.546875, 18] | [499.015625, 165.8125, 38.4375, 18.0] | [0.015625, 1.453125, -1.109375, 0.0] |
| light | CODE | 2 | [499, 198.796875, 94.640625, 18] | [499.015625, 199.8125, 91.3125, 18.0] | [0.015625, 1.015625, -3.328125, 0.0] |
| light | INPUT | 0 | [513, 413.296875, 13, 13] | [513.0, 413.125, 13.0, 13.0] | [0.0, -0.171875, 0.0, 0.0] |
| light | INPUT | 1 | [513, 438.390625, 13, 13] | [513.0, 438.21875, 13.0, 13.0] | [0.0, -0.171875, 0.0, 0.0] |

## 尝试路径及结论

1. QTextTable固定行高控制：请求34/34.4375/34.45，控制文档中行起点仍固定同一增量（该小实验使用默认cell padding，不能把其43px当产品34px）。
2. QPyTextObject intrinsicSize=34.4375，默认块布局仍35px。
3. QPyTextObject + 固定block行高34.4375，起点0/34.4375/68.875；普通固定行高段落同样可行。**这推翻“Qt无法保留小数”的笼统结论**，但尚未完成真实表格对象实现和基线绘制验收。
[layout-paths.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/four-49051cf/layout-paths.json)；[layout-paths.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/four-49051cf/layout-paths.log)

4. QFont默认/无hinting/垂直hinting宽度不变；full hinting又变成整数advance。QTextOption.useDesignMetrics对当前代码字体宽度无改善。
5. 使用QRawFont小数字号advance推导letter spacing，README.md宽差从−2.5降到−0.109375，src/到−0.046875，package.json到−0.140625。仅实验，未改字号token。
6. 直接读hmtx/head字体单位，README.md与src/取1/64后命中；package.json仍+0.015625。还没有验证跨glyph shaping/字体落位，不能只按三个样本硬编码。
[font-probe.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/four-49051cf/font-probe.json)；[font-paths.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/four-49051cf/font-paths.json)；[font-units.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/four-49051cf/font-units.json)

7. NativeTheme同状态控制24组：16组绘制紧框bbox相同，8组半像素相位不同。还未替换生产像素对齐路径，不声称已收敛。[native-metrics.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/four-49051cf/native-metrics.json)

| 暗色 | 勾选 | 倍率 | 相位 | 浏览器紧框bbox | Qt紧框bbox | max / ≥2 |
|---|---|---|---|---|---|---|
| true | true | 1 | 0 | [0, 0, 13, 13] | [0, 0, 13, 13] | 6 / 22 |
| true | true | 1 | 0.5 | [1, 1, 14, 14] | [0, 0, 14, 14] | 60 / 95 |
| true | true | 1 | 1 | [1, 1, 14, 14] | [1, 1, 14, 14] | 6 / 22 |
| true | true | 2 | 0 | [0, 0, 26, 26] | [0, 0, 26, 26] | 18 / 53 |
| true | true | 2 | 0.5 | [2, 2, 28, 28] | [1, 1, 27, 27] | 87 / 226 |
| true | true | 2 | 1 | [2, 2, 28, 28] | [2, 2, 28, 28] | 18 / 53 |
| true | false | 1 | 0 | [0, 0, 13, 13] | [0, 0, 13, 13] | 8 / 12 |
| true | false | 1 | 0.5 | [1, 1, 14, 14] | [0, 0, 14, 14] | 51 / 87 |
| true | false | 1 | 1 | [1, 1, 14, 14] | [1, 1, 14, 14] | 8 / 12 |
| true | false | 2 | 0 | [0, 0, 26, 26] | [0, 0, 26, 26] | 10 / 26 |
| true | false | 2 | 0.5 | [2, 2, 28, 28] | [1, 1, 27, 27] | 68 / 218 |
| true | false | 2 | 1 | [2, 2, 28, 28] | [2, 2, 28, 28] | 10 / 27 |
| false | true | 1 | 0 | [0, 0, 13, 13] | [0, 0, 13, 13] | 3 / 16 |
| false | true | 1 | 0.5 | [1, 1, 14, 14] | [0, 0, 14, 14] | 31 / 89 |
| false | true | 1 | 1 | [1, 1, 14, 14] | [1, 1, 14, 14] | 3 / 16 |
| false | true | 2 | 0 | [0, 0, 26, 26] | [0, 0, 26, 26] | 8 / 49 |
| false | true | 2 | 0.5 | [2, 2, 28, 28] | [1, 1, 27, 27] | 46 / 220 |
| false | true | 2 | 1 | [2, 2, 28, 28] | [2, 2, 28, 28] | 8 / 49 |
| false | false | 1 | 0 | [0, 0, 13, 13] | [0, 0, 13, 13] | 9 / 16 |
| false | false | 1 | 0.5 | [1, 1, 14, 14] | [0, 0, 14, 14] | 33 / 90 |
| false | false | 1 | 1 | [1, 1, 14, 14] | [1, 1, 14, 14] | 9 / 16 |
| false | false | 2 | 0 | [0, 0, 26, 26] | [0, 0, 26, 26] | 6 / 72 |
| false | false | 2 | 0.5 | [2, 2, 28, 28] | [1, 1, 27, 27] | 47 / 232 |
| false | false | 2 | 1 | [2, 2, 28, 28] | [2, 2, 28, 28] | 6 / 74 |

8. 阴影同背景纯色块对照：.12和.5 alpha合成纯色块两端一致，因此不能把全部阴影差异归于纯色alpha。
9. 画布pad扩大到53可消除暗色408px处的硬截断，但尾部仍有max2。
10. blur减1未改善；暗色blur减2使尾部max2降到1，仍未达标。
11. alpha改为31/255及128/255未归零。参数试验不足以证明自绘路线不可行。
[shadow-metrics.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/four-49051cf/shadow-metrics.json)；[shadow-candidate-metrics.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/four-49051cf/shadow-candidate-metrics.json)

| 候选 | 暗色 | 尾部max | ≥2 |
|---|---|---|---|
| pad53 | False | 1 | 0 |
| blur-1 | False | 1 | 0 |
| blur-2 | False | 1 | 0 |
| alpha8 | False | 1 | 0 |
| pad53 | True | 2 | 280 |
| blur-1 | True | 2 | 280 |
| blur-2 | True | 1 | 0 |
| alpha8 | True | 2 | 280 |

尾部统计ROI=[250,390,390,420]；完整375–420扫描行保存在JSON。两主题三个相位原始控制和配对图全部保存。未将全图圆角边缘差与尾部混计。

## DPI

QT_SCALE_FACTOR=1.25与1.5真实截图分别1600×1025、1920×1230。QML逻辑坐标不变，但对应Electron deviceScaleFactor参考的首代码盒y差变为+2.890625，任务框y差变为+0.65625（两主题一致）。存在额外偏移，未修。[dpi-metrics.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/four-49051cf/dpi-metrics.json)
[pair-49051cf2e4-dpi1.25-dark.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/four-49051cf/pair-49051cf2e4-dpi1.25-dark.png)
[pair-49051cf2e4-dpi1.25-light.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/four-49051cf/pair-49051cf2e4-dpi1.25-light.png)
[pair-49051cf2e4-dpi1.5-dark.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/four-49051cf/pair-49051cf2e4-dpi1.5-dark.png)
[pair-49051cf2e4-dpi1.5-light.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/four-49051cf/pair-49051cf2e4-dpi1.5-light.png)

## 命令与复现

工作目录：/home/agent/shared_workspace/pc/ai_upper

```bash
python .tmp/four-49051cf/reference.py
python .tmp/four-49051cf/shots.py
QT_SCALE_FACTOR=1.25 python .tmp/four-49051cf/shots.py
QT_SCALE_FACTOR=1.5 python .tmp/four-49051cf/shots.py
python .tmp/four-49051cf/dpi_reference.py
AI_UPPER_HOME=/tmp/ai-upper-four QT_QPA_PLATFORM=offscreen LD_LIBRARY_PATH="$PWD/.tmp/wm/usr/lib/aarch64-linux-gnu" .venv/bin/python .tmp/four-49051cf/layout_paths.py
AI_UPPER_HOME=/tmp/ai-upper-four QT_QPA_PLATFORM=offscreen LD_LIBRARY_PATH="$PWD/.tmp/wm/usr/lib/aarch64-linux-gnu" .venv/bin/python .tmp/four-49051cf/font_paths.py
python .tmp/four-49051cf/full.py
```

原始命令和脚本见 reproduce；失败探针修正包括 FixedHeight enum转换及QPyTextObject接口，最终数据只来自成功复跑。

## 全量测试

{"head": "49051cf2e4f36e2466628e2b7e84dc2e16ffae31", "exit_code": 0, "wall_seconds": 694.4640285200439, "tests": 1626, "failed": 0, "errors": 0, "skipped": 8, "junit_seconds": 693.392, "pytest_summary_seconds": 693.45, "passed": 1618}

[pytest-full.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/four-49051cf/pytest-full.log)；[pytest-result.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/four-49051cf/pytest-result.json)；[test-command.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/four-49051cf/test-command.json)

没有生产改动/新增用例，数量应与1618/8基线相同。测试通过只能说明当前代码无测试红灯，不能证明上述四项已完成。

针对性测试：2 passed，11.64s，exit 0。[targeted.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/four-49051cf/targeted.log)。这些既有断言不是零差验收。表格原版各行高度34.4375，原始DOM和Qt block/frame数据见 [table-metrics.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/four-49051cf/table-metrics.json)。
