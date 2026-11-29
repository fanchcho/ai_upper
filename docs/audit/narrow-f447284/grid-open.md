# 表格网格统一规则：仍未闭环

生产viewport.py未修改。以下全部为本轮实际运行，不用旧图代替。

|规则|倍率|主题|目标|实测|命中|
|---|---|---|---|---|---|
|ceil|1.0|dark|[86, 121, 155, 190, 224]|[86, 121, 155, 190, 224]|True|
|ceil|1.0|light|[86, 121, 155, 190, 224]|[86, 121, 155, 190, 224]|True|
|ceil|1.25|dark|[108, 151, 194, 238, 280]|[108, 152, 195, 238, 281]|False|
|ceil|1.25|light|[108, 151, 194, 238, 280]|[108, 152, 195, 238, 281]|False|
|ceil|1.5|dark|[129, 181, 232, 285, 336]|[130, 182, 233, 286, 337]|False|
|ceil|1.5|light|[129, 181, 232, 285, 336]|[130, 182, 233, 286, 337]|False|
|content|1.0|dark|[86, 121, 155, 190, 224]|[86, 121, 155, 190, 224]|True|
|content|1.0|light|[86, 121, 155, 190, 224]|[86, 121, 155, 190, 224]|True|
|content|1.25|dark|[108, 151, 194, 238, 280]|[108, 152, 194, 238, 280]|False|
|content|1.25|light|[108, 151, 194, 238, 280]|[108, 152, 194, 238, 280]|False|
|content|1.5|dark|[129, 181, 232, 285, 336]|[129, 181, 232, 285, 336]|True|
|content|1.5|light|[129, 181, 232, 285, 336]|[129, 181, 232, 285, 336]|True|
|contentdensity2|1.0|dark|[86, 121, 155, 190, 224]|[86, 121, 155, 190, 224]|True|
|contentdensity2|1.0|light|[86, 121, 155, 190, 224]|[86, 121, 155, 190, 224]|True|
|contentdensity2|1.25|dark|[108, 151, 194, 238, 280]|[107, 151, 194, 237, 280]|False|
|contentdensity2|1.25|light|[108, 151, 194, 238, 280]|[107, 151, 194, 237, 280]|False|
|contentdensity2|1.5|dark|[129, 181, 232, 285, 336]|[129, 181, 232, 285, 336]|True|
|contentdensity2|1.5|light|[129, 181, 232, 285, 336]|[129, 181, 232, 285, 336]|True|
|contentdensity4|1.0|dark|[86, 121, 155, 190, 224]|[86, 121, 155, 190, 224]|True|
|contentdensity4|1.0|light|[86, 121, 155, 190, 224]|[86, 121, 155, 190, 224]|True|
|contentdensity4|1.25|dark|[108, 151, 194, 238, 280]|[107, 151, 194, 237, 280]|False|
|contentdensity4|1.25|light|[108, 151, 194, 238, 280]|[107, 151, 194, 237, 280]|False|
|contentdensity4|1.5|dark|[129, 181, 232, 285, 336]|[129, 181, 232, 285, 336]|True|
|contentdensity4|1.5|light|[129, 181, 232, 285, 336]|[129, 181, 232, 285, 336]|True|
|density2|1.0|dark|[86, 121, 155, 190, 224]|[86, 121, 155, 190, 224]|True|
|density2|1.0|light|[86, 121, 155, 190, 224]|[86, 121, 155, 190, 224]|True|
|density2|1.25|dark|[108, 151, 194, 238, 280]|[107, 151, 193, 237, 279]|False|
|density2|1.25|light|[108, 151, 194, 238, 280]|[107, 151, 193, 237, 279]|False|
|density2|1.5|dark|[129, 181, 232, 285, 336]|[129, 181, 232, 285, 336]|True|
|density2|1.5|light|[129, 181, 232, 285, 336]|[129, 181, 232, 285, 336]|True|
|density4|1.0|dark|[86, 121, 155, 190, 224]|[86, 121, 155, 190, 224]|True|
|density4|1.0|light|[86, 121, 155, 190, 224]|[86, 121, 155, 190, 224]|True|
|density4|1.25|dark|[108, 151, 194, 238, 280]|[107, 151, 193, 237, 279]|False|
|density4|1.25|light|[108, 151, 194, 238, 280]|[107, 151, 193, 237, 279]|False|
|density4|1.5|dark|[129, 181, 232, 285, 336]|[129, 181, 232, 285, 336]|True|
|density4|1.5|light|[129, 181, 232, 285, 336]|[129, 181, 232, 285, 336]|True|
|floor|1.0|dark|[86, 121, 155, 190, 224]|[86, 121, 155, 190, 224]|True|
|floor|1.0|light|[86, 121, 155, 190, 224]|[86, 121, 155, 190, 224]|True|
|floor|1.25|dark|[108, 151, 194, 238, 280]|[107, 151, 194, 237, 280]|False|
|floor|1.25|light|[108, 151, 194, 238, 280]|[107, 151, 194, 237, 280]|False|
|floor|1.5|dark|[129, 181, 232, 285, 336]|[129, 181, 232, 285, 336]|True|
|floor|1.5|light|[129, 181, 232, 285, 336]|[129, 181, 232, 285, 336]|True|
|round|1.0|dark|[86, 121, 155, 190, 224]|[86, 121, 155, 190, 224]|True|
|round|1.0|light|[86, 121, 155, 190, 224]|[86, 121, 155, 190, 224]|True|
|round|1.25|dark|[108, 151, 194, 238, 280]|[108, 152, 195, 238, 281]|False|
|round|1.25|light|[108, 151, 194, 238, 280]|[108, 152, 195, 238, 281]|False|
|round|1.5|dark|[129, 181, 232, 285, 336]|[129, 181, 232, 285, 336]|True|
|round|1.5|light|[129, 181, 232, 285, 336]|[129, 181, 232, 285, 336]|True|

## 覆盖度采样与缺失条件

采样取x=590.4 CSS px，逐行保存原RGB、同页面透明边框RGB。覆盖度为dot(pixel-background,border-background)/dot(border-background,border-background)，避免暗色邻近背景被误选为边框。grid-reference-coverage.json是本轮真Electron原图与透明边框图；grid-candidates.json是本轮候选原始RGB。

774帧（129相位×3倍率×2主题）重复扫描：公共主行命中相位仍为0.109375/0.125/0.140625/0.15625 CSS px。此结果证明这些主行并非物理不可达；不证明任一相位具有布局依据，亦不证明逐像素RGBA相等。固定加这些数违反任务约束，未合入。grid-phase-matrix.json保留每组全部通过样本，coverage-*.scan.json保留每帧原RGB。

本轮新增规则矩阵：viewport原点floor/round/ceil、scroll content原点floor、viewport与content分别2×/4×纹理采样。floor保留1×和1.5×，1.25×第一/四条提前；round/ceil把部分错行推到下一行；content修第一/四条却让第二条晚1px；提高纹理采样没有统一命中。矩阵只排除这些实际路径，不声称穷尽全部架构。

具体仍缺：将Chromium的绘制记录坐标、滚动裁剪层原点、独立合成层矩阵和覆盖度合成映射为Qt的同一栅格原点。LayerTree中边框CSS drawRect top为325/360/394/429/463，但根绘制层与独立content层使用不同平移。仅有逻辑bbox、DPR和rowHeight不能重建对应截图状态。layer-*.json保留本轮真实snapshotCommandLog和transform；control-layer-*记录仅改will-change时同DOM几何的不同合成状态。此条件尚未实现，所以结论是**未验证/未修复**，不是引擎残差或不可达。

## 可复跑命令

`GRID_RULE=floor QT_SCALE_FACTOR=1.25 python .tmp/narrow-f447284/grid_shots.py`（可替换floor/round/ceil/content/density2/density4/contentdensity2/contentdensity4）

`QT_SCALE_FACTOR=1.25 python .tmp/narrow-f447284/coverage_shots.py`

`AUDIT_DPI=1.25 python .tmp/narrow-f447284/borderless.py`、`AUDIT_DPI=1.25 python .tmp/narrow-f447284/layers.py`、`AUDIT_DPI=1.25 python .tmp/narrow-f447284/layer-matrix.py`

此前真实失败路径未删除：docs/audit/grid-fc669d8/grid-open.md及其candidate/viewport/stroke图与LayerTree日志。这里只作为历史失败档案，不当本轮修后证据。
