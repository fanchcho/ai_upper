# A项：根层/滚动层网格物理覆盖度修复

生产提交7ceba78。原版Chromium130默认LCD策略选择层：DPR<1.5采用根层；否则采用滚动层。该阈值来自已核实原版ComputeLCDTextPreference，非扫描拟合坐标。

共用公式：phase = floor(layerSceneOrigin * DPR) - layerSceneOrigin * DPR；边框物理带 = (documentSceneOrigin + floor(rowBoundary)) * DPR + phase。每像素alpha为其与物理带的重叠面积。根层layerSceneOrigin=(0,0)，独立滚动层来自Flickable.mapToScene；文档场景原点包含滚动偏移。离屏面边界取整到窗口物理像素，图像DPR标记确保1:1合成，不再二次相位取整。2物理像素guard仅扩大透明画布，不移动内容。

生产不改文档行高、列宽、文字、居中、选区或链接。缓存键包含文档场景原点、层原点、DPR及网格几何，滚动更新覆盖度，稳定帧不重复计算整图。

失败路径：仅选择根层/滚动层而保留原离屏面，1.25结果108/152/194/238/281，不能验收。failed-local-policy.patch存实现差异；probe日志保留。物理面路径随后六组全部命中。

新增六条回归用例；red-environment-error.log为缺libEGL的收集错误；red.log为无新增实现时六条失败；targeted.log为18通过。既有断言未改。

正式截图、逐行RGB、最终全量结果由本目录results.json与pytest-result.json记录。回滚生产：git revert 7ceba78。
