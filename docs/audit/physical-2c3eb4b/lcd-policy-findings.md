# 本机默认合成策略已确认；A 项仍未闭环

本轮 Browser.getVersion：Electron 33.4.11 / Chromium 130.0.6723.191。对应官方 tag 的 third_party/blink/renderer/platform/widget/widget_base.cc:1804-1825 中，ComputeLCDTextPreference 在 device_scale_factor >= 1.5 时返回 kIgnored，否则默认 kStronglyPreferred；enable/disable-prefer-compositing-to-lcd-text 可改变策略。源码链接及 SHA256 见 chromium-lcd-policy.json。

来源：https://chromium.googlesource.com/chromium/src/+/refs/tags/130.0.6723.191/third_party/blink/renderer/platform/widget/widget_base.cc#1804

以下为本轮真实 Electron 原版三倍率、三启动策略、暗浅主题，共 18 组对照。除启动参数外夹具、窗口、DOM 与 CSS 不变。默认策略图用于验收；另两种仅作为因果控制，不冒充原版默认基准。

|DPR|主题|策略|五条主像素行|LayerTree 层数|
|---|---|---|---|---|
|1|dark|default|[86, 121, 155, 190, 224]|5|
|1|light|default|[86, 121, 155, 190, 224]|5|
|1|dark|disabled|[86, 121, 155, 190, 224]|5|
|1|light|disabled|[86, 121, 155, 190, 224]|5|
|1|dark|enabled|[86, 121, 155, 190, 224]|10|
|1|light|enabled|[86, 121, 155, 190, 224]|10|
|1.25|dark|default|[108, 151, 194, 238, 280]|5|
|1.25|light|default|[108, 151, 194, 238, 280]|5|
|1.25|dark|disabled|[108, 151, 194, 238, 280]|5|
|1.25|light|disabled|[108, 151, 194, 238, 280]|5|
|1.25|dark|enabled|[107, 151, 194, 237, 280]|10|
|1.25|light|enabled|[107, 151, 194, 237, 280]|10|
|1.5|dark|default|[129, 181, 232, 285, 336]|10|
|1.5|light|default|[129, 181, 232, 285, 336]|10|
|1.5|dark|disabled|[129, 182, 233, 285, 336]|5|
|1.5|light|disabled|[129, 182, 233, 285, 336]|5|
|1.5|dark|enabled|[129, 181, 232, 285, 336]|10|
|1.5|light|enabled|[129, 181, 232, 285, 336]|10|

`lcd-results.json` 保存逐行 RGB、透明边框背景、反推覆盖度及完整 LayerTree。`paint-*.json` 是当次 LayerTree.snapshotCommandLog 的 drawRect/translate 等命令。`browser-version-*.json` 固定实际版本。

因果结论：1.25×默认窗口层路径给108/238，启用独立合成层给107/237；1.5×默认独立合成层给181/232，禁用后给182/233。仅更换 QImage/线条覆盖度公式而不表达原版层策略选择，不能解释这两个相反要求。

这不是全部可实现映射不存在的证明。当前 QImage 原型只实现了窗口物理面；尚未实现独立滚动层的栅格/合成映射与原版层选择策略契约。原生 QTextTable、独立 QSG、QPixmap 的所有可选实现没有被本轮穷举，不能宣称当前架构不可达。

具体下一步所需能力：一个明确的层策略输入（根层栅格或独立滚动层栅格）及该层的源原点/目标矩阵；从这些状态推导覆盖度。当前 Qt 路径不会提供 Chromium 的 ComputeLCDTextPreference/层选择结果。直接复制 >=1.5 的默认策略分支会违反本轮禁止按倍率分支的约束，因此没有将它偷偷写入生产。仍未取得满足现约束的生产规则。

复跑：`python .tmp/physical-2c3eb4b/lcd-all.py`；启动器中三个策略有明确命令行参数。所有源码文件修改仅限本仓库审计重放脚本；deva源码/构建产物保持不变。

最终判定：仍未闭环。不是生产修复，也不是合格的当前架构不可达证明。
