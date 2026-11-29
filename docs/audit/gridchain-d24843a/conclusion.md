# A项仍未闭环：交不出生产规则或不可达证明

本轮没有修改生产代码，也没有重做B或其他已验收项。当前能交付的是新增绘制链取证，不能替代用户规定的两种验收物。

## 实际入口与证明边界

1. document.py先构建portable QTextTable。body.py:246–257调用prepare_table_rows，将普通表格替换为小数行高语义文本块。原生QTextDocument边框因此不是这张页面横线的实际入口；恢复它不是保持已验收布局的等价操作。没有取得其满足全部布局不变量的替代实现，故不声称已穷举该路线。
2. table_rows.py:223后的attach_row_grids以布局row_lines创建TableGridOverlay。viewport.py:100–165把逻辑原点取整，分配物理尺寸整数的QQuickPaintedItem表面，在paint里再按Flickable原点floor修正相位。
3. 离屏面接着经过Qt Quick软件场景图的祖先位置、滚动内容位置和窗口DPR合成，最后QQuickWindow.grabWindow读回。stage_probe.py记录实际paint device类型、deviceTransform绘制前后矩阵、祖先链、行边界及可取得的离屏RGBA；grid_probe.py独立记录最终窗口RGB和同状态隐藏网格背景的覆盖度。
4. Chromium LayerTree提供另一条实现的drawRect、层矩阵和最终截图，但现有Qt生产接口没有Chromium的层提升决策及tile raster-origin映射。此前同DOM的will-change控制已证明仅凭逻辑bbox和DPR不能唯一重建所有合成状态；这不证明固定默认状态不可达。

## 为什么没有不可达证明

有限原点/alpha候选失败不排除自定义物理画布、QSG节点、渲染控制等其他入口。此前扫描还有公共主行命中样本，故不能从现有数据推出“没有规则”。既未构造覆盖所有实际入口的有限完备模型，也未证明其约束无解。本轮明确交不出要求的不可达证明，不以引擎残差结案。

## 下一步需要的架构能力

需要先建立可观测、可控的单一物理栅格面：表格网格在窗口物理坐标下只栅格化一次，滚动只改变裁剪/合成映射，并能分别导出栅格前边界、离屏coverage、合成后的coverage。同时建立Chromium默认层提升与栅格原点到该物理面的映射。可评估独立QSG网格节点或受控物理QImage后端；这些是尚未实现/验证的架构方案，不保证必然解决。必须继续保留当前文本布局、居中、选区和链接行为。

本提交类型：纯审计与诊断脚本，不是生产修复。新增阶段数据也不冒充完整不可达证明。
