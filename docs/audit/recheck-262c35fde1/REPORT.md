# 最后一批遗留项：当前磁盘复核与交付

最终应用源码提交 `262c35fde1967ddd6476955d0bbba1afb5395975`，本地 develop。报告与截图是本次重新生成，未把旧执行 fc8a84eb 的状态当证据。

## 开工差异与边界

用户预期为6277a2e；实际开工已是 `a2d6365a04eecdadc41e6a0d71e1a16dbf4385c4`，其前面有38bbc27、259c056、9a496c8、a863e46四项正文修复及其审计提交。开工真实六条log/status/HEAD见 [start.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/start.log)。跟踪文件干净，六个旧审计目录未跟踪。没有回退或重复实现这些提交；重新检查源码、实际渲染和实验。[source-verification.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-262c35fde1/source-verification.json) 与 [unchanged-components.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-262c35fde1/unchanged-components.json) 记录命令及组件SHA256。

工作区 `/home/agent/shared_workspace/pc/ai_upper` 与实体别名同仓库。deva只读HEAD仍为 `63e5e18eee900f4b78dc91329dc78689376e3af8`；实际运行现有Electron产物，14个产物SHA256均与此前真实原版产物一致：[deva-manifest.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/deva-manifest.json)。不能把源码HEAD当成已重新构建的产物版本；下文CSS行号使用对应产物的归档源码。Electron基准均来自真实renderer/index.html，1280×820/DPR1/Xvfb；阴影纯色控制实验单独标注，不作为应用原版页面。

应用和测试AI_UPPER_HOME均显式在/tmp；所有本轮测试指定/tmp下的basetemp，未触碰真实~/.ai_upper。脚本、运行库与其它临时文件在工作区.tmp。本轮不push、不force、不建分支/tag、不改依赖pin。入口批已完成，不重复改动。仅核对QML产品入口；独立web入口未新拍图、未计入QML覆盖。

## 逐项判定

| 项目 | 本轮结论 | 证据与边界 |
|---|---|---|
| 正文横向、表格段距、引用后分隔线 | 已修，重新实测通过 | 六块Δx全0；正文四块Δy−0.171875；hr−0.359375。原−4px/−21.36px失效 |
| 表格行高和顶位置 | 引擎量化约束 | DOM34.4375，QTextTable绘制34；表格顶仍+2.671875，不记成零差 |
| 行内代码盒子 | 边框/padding/圆角已修；文字宽度量化受限 | README.md盒高18一致，宽−2.5；QFont/QRawFont对照见下文 |
| 任务框 | 13×13、x/色值已对齐；勾形余差未全归因 | y+0.378125；紧框有20–48像素≥2，不能全称AA |
| 七角色首启 | 覆盖完成，行为待决策 | 5+2换行；末行左偏219；本轮明确不改行为 |
| 关于版本文案 | 版本号已有修复；本轮修复文字颜色 | 262c35f，fgMuted→fgSubtle；两主题新断言改前失败、改后通过 |
| 原生标题按钮/设置遮罩 | 平台结构差异；底角已有修复 | 真桌面截图证明原版原生按钮也位于遮罩上；CDP图不含它们 |
| 双角色首启文案 | 文案相同；局部字体/头像余差未全归因 | 当前双主题图；不把整页差异都叫抗锯齿 |
| 密钥Saved成功态 | 已验证，真实OS backend | 原版safeStorage available/set/has成功，QML SecretService读回；暗浅均Saved |
| 浅色阴影尾部 | 引擎残差 | 同RGBA纯块126/126；三相位指定尾部max1，不外推全图 |
| 角色菜单 | 几何/文案、导航已有修复且本轮复验 | trigger和popup x/y/w/h全0差；Home/Up/Down/End=7/Enter均成功 |

## 正文几何：目标、路径和新实测

原版真实CSS：[redesign.css](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/redesign.css) 第1819行正文内层max780、左右padding20；第1827行grid头像32、gap12；滚动区稳定gutter8。由容器推得正文x=356+(924−8−780)/2+20+32+12=488，不是给单个块加x补偿。标题栏43、正文视口614、composer框y658及底padding32按原版盒模型保留。

[app.css](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/app.css)：777行段落margin-bottom12；782行列表padding-left1.5em=21、li上下margin2；834行quote左边框3、padding2/0/2/12、段后12；843行hr边框1、上下margin16；853行table collapse，table后12；864行cell边框1、padding6×10。DOM computed border-spacing为2px，但collapse模式不形成额外单元格间隙，不能重复加2。实际DOM和每个框取值均重新抓取：[deva-dark-body-blocks.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/deva-dark-body-blocks.json) / [deva-light-body-blocks.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/deva-light-body-blocks.json)。

生效实现：[document.py](/home/agent/shared_workspace/pc/ai_upper/app/src/markdown/document.py:630) `_rule`复用引用table尾块，用`_spacing_block`产生16px真实行盒；只改尾块bottomMargin不会进入insertFrame布局，旧“16或0都不动”原因在这里。表格topMargin承接前块bottomMargin，源码818行；QML网格测量前去掉Qt重复cell边框，避免多算2px。字号/token与单块坐标未为像素差而改动。

| 块 | Δx px | Δy px（暗浅相同） |
|---|---:|---:|
| 表格 | 0 | +2.671875 |
| 要点段落 | 0 | −0.171875 |
| 有序列表 | 0 | −0.171875 |
| 无序与任务列表 | 0 | −0.171875 |
| 外层引用 | 0 | −0.171875 |
| 分隔线 | 0 | −0.359375 |

完整当前测量 [body-six-blocks-262c35fde1.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/body-six-blocks-262c35fde1.json)，截图并排见下表。旧源码6277的改前图仅用作明确标记的before证据，绝不充当现状；[262c35fde1-dark-chat-before-after-pair.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/262c35fde1-dark-chat-before-after-pair.png) / [262c35fde1-light-chat-before-after-pair.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/262c35fde1-light-chat-before-after-pair.png)。

原版表格font13、line-height21.45，DOM实际34.4375=21.4375+12+1；4行外框138.75。控制实验重新运行：

- [row-experiment.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/row-experiment.json)：固定行盒34.4375或34.45，Qt边框1时行距35、移除重复边框后34；不是block margin造成的35。
- [table-box-experiment.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/table-box-experiment.json)：bottomMargin分别0/1/12，后块y=137.09375/138.09375/149.09375，行距均34。段距能精确生效，已修那部分与行距分开计。
- [outer-border-experiment.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/outer-border-experiment.json)：顶/底各0.5px使后块增加2px，无法用此路径表达CSS合计1px外边框。可见网格136，对原版138.75的2.75差由四行量化与外边框表达共同构成。
- 命令及exit0：[experiment-commands.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/experiment-commands.json)。不会通过改输入行高或加坐标偏移消除残差。

## 行内代码与任务框

原版`app.css:885–895` `.md-inline`：mono、0.88em、padding1px5px、border1px、radius4、background bg-inset。当前[inline.py](/home/agent/shared_workspace/pc/ai_upper/app/src/markdown/inline.py:69)已用QQuickPaintedItem画圆角盒，文字仍走QTextDocument选择/复制；普通非QML文档保留可移植回退，不能把它和QML显示路径混为一谈。

当前README.md原版73.984375×18、QML71.484375×18，Δx+0.015625、Δy+1.890625；src/宽差−1.109375、package.json−3.328125。[inline-geometry-262c35fde1.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/inline-geometry-262c35fde1.json)。原版实际字体由CDP读取为DejaVu Sans Mono，[original-inline-font.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/original-inline-font.json)。当前font函数使用整数pixelSize；用fractional pointSize替代仍得到11/11.44相同advance59.484375、11.5/12相同64.96875，四种hinting一致；QRawFont设置11.44可得61.875，说明它是另一套绘制能力，不等于现有可选中的QTextLayout路径支持相同度量。[fractional-font-experiment.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/fractional-font-experiment.log)、[font-boxes.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/font-boxes.json)。报告不宣称盒子/字形所有像素都一致。

任务框原版CSS876行只有margin-right6/vertical-align middle，外形来自Linux Chromium disabled native input；实测13×13，约2px外圆角、1px边线、UA左margin4。当前框13×13、Δx0、Δy+0.378125。新紧框机器数据 [task-shape-current.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/task-shape-current.json)：暗checked48像素/max41，unchecked20/max10；浅checked30/max20，unchecked20/max10，均以13×13统计。已实现边框和尺寸；原生勾形与QPainter路径残差**未全归因**，不冒称全为抗锯齿。相位边界的历史独立实验仍可复跑：[checkbox-phase-control.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/checkbox-phase-control.json)；本轮新截图及紧框差值确认现状。

## 首启七角色与双角色

本轮重新读取同七份角色文件并真实Electron/QML双主题拍摄，[quick-seven-geometry-262c35fde1.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/quick-seven-geometry-262c35fde1.json)。双方14份角色文件哈希逐一相同：[夹具核验](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/seven-fixture-integrity.json)。两端都5+2；原版首行146高、QML150高（+4），y−2.25；末行y+1.75。原版末行x680/826，QML461/607，均左偏219。按角色身份匹配：analyst/designer各+146，Deva−292，其余首行x相同。这是排序/Grid对齐与CSS flex布局行为差异，不能归因AA；按用户“不改行为”，保留待决策。

双角色标题、提示、角色说明原始字符串一致。两张卡片尺寸130×150、gap16；当前QML y395与原版394.75残余0.25，文本leading和SVG边缘还有局部余差，不将全部像素差归为引擎残差。当前empty双主题配对见逐页表；本轮原版DOM另见 [dark](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/deva-dark-quick-two.json) / [light](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/deva-light-quick-two.json)。

## 关于页、原生控件、角色菜单、密钥与阴影

**本轮新增修复262c35f**：版本号已是0.1.17，但版本文案原来使用fgMuted，原版实际`.cf-about__ver`用fgSubtle。对应产物CSS `redesign.css:3669–3673`，当前deva源码同规则位于3456–3460。真实DOM颜色暗rgb(113,113,122)、浅rgb(138,138,148)：[about-live-dark.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/about-live-dark.json) / [about-live-light.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/about-live-light.json)。修改仅[SettingsModal.qml](/home/agent/shared_workspace/pc/ai_upper/app/src/qml/SettingsModal.qml:1618)颜色引用，既有断言不变，新增两个主题回归。[about-before-tests.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/about-before-tests.log) 2 failed/3 passed，实际旧色暗#a1a1aa、浅#5c5c66；[about-after-tests.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/about-after-tests.log) 5 passed/28.90s。改前改后图 [262c35fde1-dark-about-before-after-pair.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/262c35fde1-dark-about-before-after-pair.png) / [262c35fde1-light-about-before-after-pair.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/262c35fde1-light-about-before-after-pair.png)。关于logo栅格边缘及文本leading没有全量归因，不冒称页面像素完全一致。

**原生控件**：只读Electron主进程index.ts:102–118定义titleBarStyle hidden及40px原生overlay；QML Main.qml:436起为32×40自绘按钮。真实桌面 [electron-native-screen-a2d6365.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/electron-native-screen-a2d6365.png) 可以看到设置遮罩外原生控件，CDP截图不包含这层。新控件ROI比较 [native-controls-metrics.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/native-controls-metrics.json) / [native-controls-262c35fde1-pair.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/native-controls-262c35fde1-pair.png)；96×40控件ROI最大色差9，≥2像素41，bbox=[75,15,85,25]，均位于关闭符号；该局部笔画差仍未完全归因。它与网页坐标截图的结构不可比原因明确，不是“漏遮罩”。设置底角修复292eb49仍在，当前角点像素见 [roles-corners-262c35fde1.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/roles-corners-262c35fde1.json)；未新增坐标补偿。其它OS原生边框未验证。

**角色菜单**：两角色trigger x469/y327.5/w510/h32，popup x469/y365.5/w510/h199.75，两端四项全0差；CSS外radius12/trigger6/选中行8，border1+padding6，描述行48.75，实测 [roles-live-geometry.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/roles-live-geometry.json)。本轮QML测量 [roles-corners-262c35fde1.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/roles-corners-262c35fde1.json)；相同角色文本、All personas/Including personas created later/Only these personas一致。七角色导航复跑 [menu-a2d6365/dark.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/menu-a2d6365/dark.log) / [menu-a2d6365/light.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/menu-a2d6365/light.log)：初始contentY0、视口318、Home0/Down1/Up0/End7/Enter持久化/All关闭，暗浅exit0，原预期未放宽。既有修复2857fad/83861b4/45f073a源码仍在，改前改后原始同状态图可查 [pair-b2e253aafc-dark-menu-padding-before-after.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/close-b2b1844e6d/pair-b2e253aafc-dark-menu-padding-before-after.png) / [pair-b2e253aafc-light-menu-padding-before-after.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/close-b2b1844e6d/pair-b2e253aafc-light-menu-padding-before-after.png)。字体墨迹/头像SVG仍有余差，几何对齐不等于整菜单逐像素相等。

**密钥成功态**：[os-launch-final.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/os-launch-final.log) 真GNOME SecretService读写通过，Electron参数--password-store=gnome-libsecret，safeStorage available=true、set.ok=true、has=true；真实输入回调暗浅Saved，QML真实输入→桥→vault→GNOME，重开Configured。[os/electron-safe-storage.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/os/electron-safe-storage.json)；双主题Saved同状态配对见下表。未使用file backend充当safeStorage。成功标记得到验证；textarea换行、密码掩码点大小、滚动条占位等可见余差没有全部归因，成功图不等于整页视觉全等。

**阴影尾部**：生产SoftShadow对同RGBA纯块与真实Electron CSS控制实验。phase0/0.5/1的纯块双方均(126,126,126)，x320/y390..410尾部max差1；全控制图max30，不能据此给全图免检。[shadow-results.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/shadow-results.json) / [shadow-a2d6365-phase-0-pair.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/shadow-a2d6365-phase-0-pair.png) / [shadow-a2d6365-phase-0.5-pair.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/shadow-a2d6365-phase-0.5-pair.png) / [shadow-a2d6365-phase-1-pair.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/shadow-a2d6365-phase-1-pair.png)。没有改token或位移补偿。

## 逐页机器指标

当前源码262c35fde1；max是RGB单通道最大差，≥2表示任意通道≥2。全图1280×820，不配准、不缩放、不补偿。bbox为[x0,y0,x1,y1)；并排左真实Electron、右QML。原版像素文件以初始审计HEAD a2d6365标识拍摄批次，deva实际HEAD和产物哈希另见manifest。Saved图原始文件在os/，配对图名含最终HEAD。

| 页面 | 主题 | 最大色差 | ≥2像素数 / 占比 | bbox | 差异描述 | 判定 | 并排图 |
|---|---|---:|---:|---|---|---|---|
| 正文 | dark | 230 | 42920 / 4.0892% | [0, 12, 1280, 810] | 段距/横向已修；表高与字体量化 | 已修+引擎约束 | [图](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/262c35fde1-dark-chat-after-full-pair.png) |
| 首启七角色 | dark | 255 | 90010 / 8.5756% | [0, 12, 1269, 810] | 末行左偏219与排序/行高差 | 待决策 | [图](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/262c35fde1-dark-quick-seven-pair.png) |
| 正文 | light | 248 | 41967 / 3.9984% | [0, 12, 1280, 810] | 段距/横向已修；表高与字体量化 | 已修+引擎约束 | [图](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/262c35fde1-light-chat-after-full-pair.png) |
| 首启七角色 | light | 255 | 89264 / 8.5046% | [0, 12, 1269, 810] | 末行左偏219与排序/行高差 | 待决策 | [图](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/262c35fde1-light-quick-seven-pair.png) |
| empty | dark | 230 | 12597 / 1.2002% | [0, 12, 1269, 810] | 文案一致；SVG/文字墨迹局部残差未全归因 | 部分未验证 | [图](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/262c35fde1-dark-empty-pair.png) |
| settings-general | dark | 218 | 16128 / 1.5366% | [0, 0, 1280, 810] | 原生overlay结构及字体/控件余差 | 部分未验证 | [图](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/262c35fde1-dark-settings-general-pair.png) |
| settings-models | dark | 218 | 10420 / 0.9928% | [0, 0, 1280, 810] | 入口不重做；字体/图标余差 | 部分未验证 | [图](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/262c35fde1-dark-settings-models-pair.png) |
| settings-extensions | dark | 218 | 14650 / 1.3958% | [0, 0, 1280, 810] | 入口不重做；字体/图标余差 | 部分未验证 | [图](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/262c35fde1-dark-settings-extensions-pair.png) |
| settings-about | dark | 218 | 10510 / 1.0013% | [0, 0, 1280, 810] | 版本配色已修；logo/字体余差 | 已修+部分未验证 | [图](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/262c35fde1-dark-settings-about-pair.png) |
| skill-detail | dark | 218 | 15070 / 1.4358% | [0, 0, 1280, 810] | 文本/图标余差；全页不全等 | 部分未验证 | [图](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/262c35fde1-dark-skill-detail-pair.png) |
| roles-popup | dark | 218 | 26685 / 2.5424% | [0, 0, 1280, 810] | 几何/文案一致；字体/SVG余差 | 已修+部分未验证 | [图](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/262c35fde1-dark-roles-popup-pair.png) |
| secret-saved | dark | 218 | 28667 / 2.7312% | [0, 0, 1280, 810] | 真实成功态；掩码点/文本区/滚动条余差 | 成功态已验证，样式部分未验证 | [图](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/262c35fde1-dark-secret-saved-pair.png) |
| empty | light | 248 | 11686 / 1.1134% | [0, 12, 1269, 810] | 文案一致；SVG/文字墨迹局部残差未全归因 | 部分未验证 | [图](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/262c35fde1-light-empty-pair.png) |
| settings-general | light | 224 | 16097 / 1.5336% | [0, 0, 1280, 810] | 原生overlay结构及字体/控件余差 | 部分未验证 | [图](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/262c35fde1-light-settings-general-pair.png) |
| settings-models | light | 216 | 12708 / 1.2107% | [0, 0, 1280, 810] | 入口不重做；字体/图标余差 | 部分未验证 | [图](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/262c35fde1-light-settings-models-pair.png) |
| settings-extensions | light | 216 | 17024 / 1.6220% | [0, 0, 1280, 810] | 入口不重做；字体/图标余差 | 部分未验证 | [图](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/262c35fde1-light-settings-extensions-pair.png) |
| settings-about | light | 131 | 12742 / 1.2140% | [0, 0, 1280, 810] | 版本配色已修；logo/字体余差 | 已修+部分未验证 | [图](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/262c35fde1-light-settings-about-pair.png) |
| skill-detail | light | 224 | 17275 / 1.6459% | [0, 0, 1280, 810] | 文本/图标余差；全页不全等 | 部分未验证 | [图](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/262c35fde1-light-skill-detail-pair.png) |
| roles-popup | light | 254 | 27926 / 2.6606% | [0, 0, 1280, 810] | 几何/文案一致；字体/SVG余差 | 已修+部分未验证 | [图](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/262c35fde1-light-roles-popup-pair.png) |
| secret-saved | light | 224 | 31411 / 2.9927% | [0, 0, 1280, 810] | 真实成功态；掩码点/文本区/滚动条余差 | 成功态已验证，样式部分未验证 | [图](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/262c35fde1-light-secret-saved-pair.png) |

完整ROI/改前/改后指标 [page-metrics-262c35fde1.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/page-metrics-262c35fde1.json)，当前PNG/HTML/视觉树/DOM数据同目录。

## 真实命令、重试与未验证边界

- 页面QML：`python .tmp/recheck-a2d6365/shots.py`，内部明确调用仓库`.venv/bin/python`并逐页设置/tmp AI_UPPER_HOME，[verified-qml-capture.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/verified-qml-capture.json)记录16条命令/exit/HEAD；七角色 [verified-quick-capture.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/verified-quick-capture.json)。
- 真Electron：[reproduce/electron.py](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/reproduce/electron.py)与[reproduce/reference.mjs](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/reproduce/reference.mjs)，body与quick脚本同reproduce目录；只读入口`/home/agent/shared_workspace/deva/apps/desktop/out/main/index.js`。
- 控制实验：[experiment-commands.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/experiment-commands.json)；阴影`node .tmp/recheck-a2d6365/shadow.mjs`及仓库venv执行shadow.py；密钥`AI_UPPER_HOME=/tmp/ai-upper-recheck/.tmp/os TMPDIR=$PWD/.tmp/recheck-a2d6365 .venv/bin/python .tmp/recheck-a2d6365/os-launch.py`。
- 图像计算使用系统Python的Pillow；仓库venv不含Pillow，首次测量原始`ModuleNotFoundError: PIL`保存在 [measure-venv-error.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/measure-venv-error.log)，换已有系统Python，不改依赖pin。
- 第一次原版临时home未复制personas，取得无角色空态，明确排除在最终指标之外，原图保留于rejected-empty-personas/。复制真实同角色文件后重拍。正文fixture在Electron存活时复制_index被内存空状态覆盖，首次DOM为空；停进程后重新复制fixture再启动解决。没有拿空页当正文。
- 时间标签发现原版23 hr/QML21 hr；补齐CDP `Page.enable`后，Page.addScriptToEvaluateOnNewDocument真正生效。现在两端固定1795915200000，均21 hr：[time-dark.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/time-dark.json) / [time-light.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/time-light.json)，不是样式问题。
- 一次密钥复跑误用系统Python缺keyring，原始错误 [os-launch-final-wrong-python.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/os-launch-final-wrong-python.log)；改用现有仓库venv后真实OS成功，不安装/改pin。停止Electron产生core文件，移动到工作区.tmp隔离；未作为测试/应用运行成功的证据。
- 全页图还有未逐像素归因区域；不能宣布“所有不一致全修完”或“全部只是AA”。其它DPI/字号倍率/OS、长行inline跨行圆角与选择态、独立web入口仍未验证。七人首启行为保持不变，等待后续产品决策。

## 提交与全量测试

已有独立修复：38bbc27604789eae6a6829beab12a6359a67928f（段距/hr）；259c0562bdf316a2d38980efb52504b2a210625f（容器/边框）；9a496c813119977efc0324d46a25138e38b544d6（inline/task）；a863e46134d4b8c4b849f78019e64387a0d6972b（分块继承段距）。本轮新修复262c35fde1967ddd6476955d0bbba1afb5395975（About fg-subtle）。各项均可`git revert <hash>`独立回滚；未执行revert。[commits.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-262c35fde1/commits.log)。新修复提交后真实status [status-after-262c35f.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-a2d6365/status-after-262c35f.log)，仅审计目录未跟踪。

全量入口由pytest.ini testpaths=app/tests确认，CI validate.yml也运行app/tests。最终命令完整见 [test-command.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-262c35fde1/test-command.json)：单进程`python -m pytest -q --tb=short --basetemp=/tmp/ai-upper-recheck/.tmp/final-pytest --junitxml=.../pytest.xml`，无xdist/-k/ignore/删测试。

开工那次完整运行1605 passed/8 skipped，671.09s、exit0，但运行期间新增About修复，故保留为诊断结果而**不作为最终源码验收**。最终结果将在下方独立填写。基线1600+既有正文回归5+本轮About暗浅2=1607，计数变化有来源，既有断言未放宽。

最终源码262c35fde1的完整结果：**1607 passed, 8 skipped in 714.19s (0:11:54)，exit 0**；墙钟715.147s。JUnit实际计数{'total': 1615, 'passed': 1607, 'skipped': 8, 'failed': 0, 'errors': 0}。完整日志 [pytest-full.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-262c35fde1/pytest-full.log)，[结果JSON](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-262c35fde1/pytest-result.json)，[JUnit](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-262c35fde1/pytest.xml)，[计数](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-262c35fde1/test-counts.json)，[8条原始跳过原因](/home/agent/shared_workspace/pc/ai_upper/docs/audit/recheck-262c35fde1/skip-reasons.json)。跳过项与既有基线一致，不等于已验证。

8条跳过具体为2条Windows专属、2条需APPBUILD_E2E=1的本地构建E2E、4条缺少Studio宿主接口的契约测试；本轮未新增跳过、未启用构建E2E，均保留为未验证覆盖。
