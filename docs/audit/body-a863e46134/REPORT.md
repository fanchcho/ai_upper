# 正文 QTextDocument 最终闭环审计

源码基准 `a863e46134d4b8c4b849f78019e64387a0d6972b`，分支 develop，窗口 1280×820、DPR=1，暗/浅两主题。开工 HEAD 为 `6277a2e4900f2700a97b7df4b6431e3d81a0799d`。[开工真实 Git 输出](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/start.log)。额外入口那批提交完整保留，本批不改入口。

原版只读仓库本轮开工 HEAD `63e5e18eee900f4b78dc91329dc78689376e3af8`；运行的是该目录现有 Electron 产物。其 14 个实际产物 SHA256 与前轮 0c65ec85f4 对应产物完全相同，不将可变工作树 HEAD 误当成重编译产物版本。[deva-manifest.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/deva-manifest.json)，[electron-version.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/electron-version.json)。CSS 引用是产物对应的 0c65ec85f4 源码副本：[app.css](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/app.css)、[redesign.css](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/redesign.css)。原版 Electron/33.4.11、Chromium 130；未造 Chromium harness 原版页，所有页面图来自实际 renderer/index.html。

本轮只核对 QML 入口；web 入口没有修改、没有新截图，不能并入 QML 覆盖。应用启动显式 AI_UPPER_HOME 指 /tmp；脚本/探针放仓库 .tmp。最早一次定向67条测试未指定basetemp，QML测试夹具按TMPDIR在仓库.tmp下覆盖了home，属于路径约束偏差，没有触碰真实~/.ai_upper；之后所有含QML夹具的验证均显式--basetemp=/tmp/ai-upper-body/.tmp/...，最终全量也如此。临时 seed 的 deva/personas 与原版 personas 采用相同七份文件；排序差异本身作为发现保留。夹具时间固定 `1795915200000`，[fixture-manifest.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/fixture-manifest.json)。没有 push、force、分支/tag 或依赖 pin 改动。

## 需求核对

- [x] 从真实原版 CSS/DOM 推导正文、表格、引用和分隔线目标。
- [x] 保留改前双主题，改后同状态重拍；每页机器指标及并排图。
- [x] 表格行高和块间距分离控制实验，六块重新测量。
- [x] 行内代码圆角、边框、padding 绘制；任务框按实际禁用态绘制并量化残差。
- [x] 七角色换行与末行布局真实 Electron/QML 双主题配对。
- [x] 实现按项本地提交；既有断言未改，测试文件未删。
- [x] 最终单进程全量测试通过（以原始结果文件为准）。

## 已修

1. **正文容器盒模型**。`redesign.css:1695` 稳定滚动条 gutter=8，`:1819` 居中 780 宽 border box，左右 padding20，`:1827` 头像32+gap12，得正文 x=356+(924−8−780)/2+20+32+12=488。QML 旧起点484改为同一表达式，没有对各正文块加补偿。原版标题栏43=26内容+8×2+1，消息区 y43/h614；composer y657/框y658，底部 padding32=20+12，见 [header-boxes.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/header-boxes.json)。
2. **表格前段距**。`app.css:777` 段后距12；QTextCursor.insertTable 不承接前一块 bottomMargin。迁移到 QTextTable topMargin，控制实验 Before→table 从23.09375恢复35.09375。[geometry-before-tests.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/geometry-before-tests.log) 两条新断言在旧实现真实失败；[geometry-tests.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/geometry-tests.log) 67 passed。
3. **引用后分隔线**。`app.css:834–847` 引用 padding2/12，段后距12与 hr margin16折叠成16。旧 `_hairline` 改尾块 bottomMargin 不生效，且后一段又多插入空块。改为复用 Qt 表格/frame 的前后尾块形成16px行盒，rule仍1px，不改文字坐标。[geometry-probe.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/geometry-probe.json) 给出旧路径和对照路径；当前后间距精确16，前间距约15.8125受引用行框取整影响。常规段落/h2路径本轮保持，未把该局部修复泛化成所有 Markdown 分隔线完全一致。
4. **重复边框与单元格排版**。QML 自绘网格时先去掉 Qt 单元格隐藏边框再测量；原生复制文档仍保留自己的边框。原来的表格左多2px消失。CSS左右10px padding+共享border按字符 advance分配，三NBSP不再按字体自然宽度猜测；竖向按6px padding+half leading计算，撤销23px隐形strut对基线的影响。背景移到文字下层，避免盖住行内圆角盒子；重建时同时销毁，防止半透明底色叠加。
5. **行内盒子**。`app.css:885–895`：mono、0.88em、padding1px5px、radius4、1px border、bg-inset；QML用自绘盒子，原生文档文本仍可选择/复制，没有把正文换成截图。表格11.44px字号边界另列下节。字体族恢复原版 CSS 的 fallback 顺序，不改字号/token凑像素。
6. **任务框**。`app.css:876–882` 仅 margin-right6与vertical-align middle；原版实测为浏览器 disabled native checkbox，13×13、UA margin3/6/3/4、圆角像素外缘约2、描边1。实际DOM是 li>p>input，去圆点选择器没有命中，所以保留圆点。checked/unchecked 原版纯色取样：暗117/59、浅209/248，unchecked边线暗98/浅208，已实现。[reference-inline-shape.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/reference-inline-shape.json) 与原图裁剪可复核。

## 引擎量化约束（附实验，不能记成全像素已修）

表格原版真实 `line-height:21.45px`，DOM行高34.4375=21.4375+12+1；四行外框138.75=4×34.4375+1。Qt控制实验 [row-experiment-final.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/row-experiment-final.json)：相同34.4375/34.45固定行盒，Qt边框1时行距35、去掉重复边框后34；调低为33.45、调高34.9仅离散跳档。没有把输入行高改成经验值去匹配。前后 margin0/1/12的独立实验 [table-box-experiment.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/table-box-experiment.json) 表明后继段落严格移动0/1/12，与行距独立。

当前四行可见网格高136，原版138.75，包含4×0.4375行距差与外侧两半边框合计1px的表达差。把首/末cell分别补CSS半边框0.5的控制实验，Qt总高却增2px，并不能精确增1，见 [outer-border-experiment.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/outer-border-experiment.json)。因此不偷偷补半像素位置/改token。当前表格顶差+2.671875可复算：段后参考点−0.171875 + 实际gap差0.09375 + 表高差2.75。其余文字块位置已降到下表数值。

| 块 | Δx px | Δy px |
|---|---:|---:|
| 表格 | +0.000000 | +2.671875 |
| 要点段落 | +0.000000 | -0.171875 |
| 有序列表 | +0.000000 | -0.171875 |
| 无序任务列表 | +0.000000 | -0.171875 |
| 外层引用 | +0.000000 | -0.171875 |
| 分隔线 | +0.000000 | -0.359375 |

暗/浅结果相同，完整 [body-six-blocks-a863e46134.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/body-six-blocks-a863e46134.json)。旧六块数值作废。

六块表测的是布局盒起点，不是每个字的墨迹基线。正文CJK混排行的Qt fallback字体ascent可达到16.234375，而原版CSS主字体strut的canvas fontBoundingBoxAscent为13；因此盒起点接近零差不代表文字墨迹也零差。[font-boxes.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/font-boxes.json) 与 [qml-259c0562bd-inline-candidate-dark-chat.png.blocks.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/qml-259c0562bd-inline-candidate-dark-chat.png.blocks.json) 保留基线、ascent/descent原值；本轮没有用baselineOffset/坐标补偿抹掉该差别。

行内 `README.md` 原版字号11.44、width73.984375、height18，当前width71.484375、height18；主要是 QFont 将11.44落成11px。四种hinting在11/11.44/11.5/12/12.32的控制实验都显示该量化，QRawFont可表达11.44但不是QTextLayout的原生选择/排版路径。[fractional-font-experiment.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/fractional-font-experiment.log)、[original-inline-font.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/original-inline-font.json)、[font-boxes.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/font-boxes.json)。同一字体实际是DejaVu Sans Mono，不是字体名猜测。盒子border/padding/radius已修，文字宽度不能标成一致。

任务框尺寸和x一致；y差+0.378125。13×13紧框比较（坐标差另列，不变换整页）暗checked48像素≥2/max41、unchecked20/max10；浅checked30/max20、unchecked20/max10。[task-shape-metrics.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/task-shape-metrics.json)。原版与Qt都做0/0.5/1px相位实验：[checkbox-phase-control.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/checkbox-phase-control.json)、[electron-checkbox-phase-control.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/electron-checkbox-phase-control.png)、[qt-checkbox-phase-control.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/qt-checkbox-phase-control.png)。相位足以造成大量边缘变化，但**不能证明现有全部差异都是AA**；native勾形与QPainter路径仍存在形态/栅格边界，未标为逐像素闭环。

## 七角色覆盖结果

真实原版5+2换行，第一行146高、第二行150高，最后两张x680/826。QML也是5+2，但全行统一150高，末行x461/607，各左偏219；第一行y差−2.25、高+4，末行y差+1.75。两主题相同。排序也不一致：原版 analyst/designer/Deva/reviewer/tester/writer/小码酱，QML Deva/analyst/designer/reviewer/tester/writer/小码酱；逐角色配对后 analyst/designer各右偏146，Deva左偏292，不能按序号误配为同一角色。[quick-seven-geometry-a863e46134.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/quick-seven-geometry-a863e46134.json)。这不是引擎抗锯齿，是 Grid全局行高/左对齐与CSS flex逐行stretch/center的行为差异。本轮用户明确“不要求改行为”，只完成覆盖和量化；没有擅自修改。

## 逐页机器对照

max为RGB单通道最大绝对差，≥2像素指任一通道差≥2；未缩放、未图像配准、未位移。full=1280×820；body为明确ROI(480,75,1190,595)，bbox相对ROI。并排左真Electron、右QML；改前改后图另存。

| 页面 | 主题 | 最大色差 | ≥2像素 / 占比 | 差异描述与bbox | 判定 | 并排图 |
|---|---|---:|---:|---|---|---|
| 正文（before/full） | dark | 230 | 57120 / 5.4421% | [0, 9, 1280, 810]；段距、分隔线和横向盒模型已修；表格/字体量化仍有残差 | 改前证据 | [a863e46134-dark-chat-before-full-pair.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/a863e46134-dark-chat-before-full-pair.png) |
| 正文（before/body） | dark | 208 | 31788 / 8.6100% | [4, 0, 704, 511]；段距、分隔线和横向盒模型已修；表格/字体量化仍有残差 | 改前证据 | [a863e46134-dark-chat-before-body-pair.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/a863e46134-dark-chat-before-body-pair.png) |
| 正文（after/full） | dark | 230 | 42943 / 4.0914% | [0, 12, 1280, 810]；段距、分隔线和横向盒模型已修；表格/字体量化仍有残差 | 已修部分 + 引擎量化约束 | [a863e46134-dark-chat-after-full-pair.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/a863e46134-dark-chat-after-full-pair.png) |
| 正文（after/body） | dark | 208 | 20653 / 5.5940% | [8, 11, 704, 513]；段距、分隔线和横向盒模型已修；表格/字体量化仍有残差 | 已修部分 + 引擎量化约束 | [a863e46134-dark-chat-after-body-pair.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/a863e46134-dark-chat-after-body-pair.png) |
| 首启七角色（after/full） | dark | 255 | 90008 / 8.5755% | [0, 12, 1269, 810]；7 人均已覆盖；排序、末行靠左与同行高度差仍存在，本轮按要求不改行为 | 覆盖已补齐，行为差异保留 | [a863e46134-dark-quick-seven-pair.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/a863e46134-dark-quick-seven-pair.png) |
| 正文（before/full） | light | 248 | 56142 / 5.3489% | [0, 9, 1280, 810]；段距、分隔线和横向盒模型已修；表格/字体量化仍有残差 | 改前证据 | [a863e46134-light-chat-before-full-pair.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/a863e46134-light-chat-before-full-pair.png) |
| 正文（before/body） | light | 224 | 31756 / 8.6013% | [4, 0, 704, 511]；段距、分隔线和横向盒模型已修；表格/字体量化仍有残差 | 改前证据 | [a863e46134-light-chat-before-body-pair.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/a863e46134-light-chat-before-body-pair.png) |
| 正文（after/full） | light | 248 | 41991 / 4.0007% | [0, 12, 1280, 810]；段距、分隔线和横向盒模型已修；表格/字体量化仍有残差 | 已修部分 + 引擎量化约束 | [a863e46134-light-chat-after-full-pair.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/a863e46134-light-chat-after-full-pair.png) |
| 正文（after/body） | light | 224 | 20562 / 5.5693% | [8, 11, 704, 513]；段距、分隔线和横向盒模型已修；表格/字体量化仍有残差 | 已修部分 + 引擎量化约束 | [a863e46134-light-chat-after-body-pair.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/a863e46134-light-chat-after-body-pair.png) |
| 首启七角色（after/full） | light | 255 | 89264 / 8.5046% | [0, 12, 1269, 810]；7 人均已覆盖；排序、末行靠左与同行高度差仍存在，本轮按要求不改行为 | 覆盖已补齐，行为差异保留 | [a863e46134-light-quick-seven-pair.png](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/a863e46134-light-quick-seven-pair.png) |

[暗色改前/改后](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/a863e46134-dark-chat-before-after-pair.png)；[浅色改前/改后](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/a863e46134-light-chat-before-after-pair.png)。详细数据 [page-metrics-a863e46134.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/page-metrics-a863e46134.json)、[inline-geometry-a863e46134.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/inline-geometry-a863e46134.json)。

## 提交与验证

| commit | 内容 | 独立回滚 |
|---|---|---|
| `38bbc27604789eae6a6829beab12a6359a67928f` | 修复正文：恢复表格段距与引用后分隔线布局 | `git revert 38bbc27604789eae6a6829beab12a6359a67928f` |
| `259c0562bdf316a2d38980efb52504b2a210625f` | 修复正文几何：按 CSS 盒模型分配视口与单元格边框 | `git revert 259c0562bdf316a2d38980efb52504b2a210625f` |
| `9a496c813119977efc0324d46a25138e38b544d6` | 对齐正文行内盒子：CSS 圆角边框与禁用任务框 | `git revert 9a496c813119977efc0324d46a25138e38b544d6` |
| `a863e46134d4b8c4b849f78019e64387a0d6972b` | 修复正文分块：保留首表格继承的段后距 | `git revert a863e46134d4b8c4b849f78019e64387a0d6972b` |

每项改前/改后同状态配对图与原图绝对路径见 [commit-screenshot-pairs.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/commit-screenshot-pairs.json)；分块修复前后这份短会话图完全一致，差异在既有长文档分块测试中验证。

目标测试 [geometry-final-tests.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/geometry-final-tests.log) 68 passed；[inline-final-tests.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/inline-final-tests.log) 68 passed。测试只新增，未删除/放宽既有断言。

最终全量真实命令与环境 [test-command.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/test-command.json)；完整日志 [pytest-full.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/pytest-full.log)；[pytest-result.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/pytest-result.json)；[pytest.xml](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/pytest.xml)。

当前结果：`1605 passed, 8 skipped in 672.93s (0:11:12)`，exit `0`，墙钟 `673.8978671199875`。

计数基准：用户旧基线1593，前轮新增6条回归到1599；额外入口批新增1条到1600（前轮662.16秒日志在entries-b2e253a）。本轮新增正文段距/引用规则2条、QML盒模型1条、inline暗浅参数化2条，共+5，预期1605 passed/8 skipped。本轮JUnit [test-counts.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/test-counts.json) 共1613项：1605通过/8跳过/0失败/0错误。8条跳过的原文见 [skip-reasons.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/skip-reasons.json)，不能算验证通过。

全量首轮发现4条既有分块等价断言失败，根因是scratch分块首表格没有读取继承的bottomMargin；[chunk-tests.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/chunk-tests.log)、[chunk-fix-experiment.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/chunk-fix-experiment.log)。首轮完整结果1601 passed/8 skipped/4 failed，667.80秒、exit1，见 [diagnostic-pytest-full.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/diagnostic-pytest-full.log) 与 [diagnostic-pytest-result.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/diagnostic-pytest-result.json)。修复提交a863e46；原测试未改，[chunk-fixed-tests.log](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/chunk-fixed-tests.log) 22 passed。随后再完整复跑，不改断言。

## 仍缺覆盖与保留差异

- 不宣称字体/原生checkbox勾形像素完全一致；量化和边界见上文。
- 七人末行居中与逐行高度是已证实且按本轮边界保留的行为差异，不是“尚未截图”。
- 本轮仅1280×820、DPR1、默认文本倍率、Linux Electron。不同DPI/倍率、长行代码跨行圆角/选择态、其他平台原生checkbox不作为已验证。
- 普通QTextDocument非QML消费者保留其EN SPACE/任务符号回退；web入口未新增覆盖，不能套用QML结论。
- 本轮未重跑之前的密钥D-Bus成功态、角色菜单/AvatarStack/阴影任务；前轮证据保留，不能把本轮正文图当这些页面的新验收。

可复跑脚本保存于 [reproduce目录](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/reproduce)，原始fixture与manifest同目录。原版只读校验见 [repository-integrity.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/repository-integrity.json)；路径偏差原始记录见 [path-deviation.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-6277a2e490/path-deviation.json)。最终Git状态随交付保存。

最终交付验证：[delivery-validation.json](/home/agent/shared_workspace/pc/ai_upper/docs/audit/body-a863e46134/delivery-validation.json)。本次证据提交只归档报告、图片、日志和复跑脚本；源码/测试基准仍为a863e46134，提交证据后不重跑未改动的应用测试。
