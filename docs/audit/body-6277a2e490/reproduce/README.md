# 本轮真实命令与运行条件

从 `/home/agent/shared_workspace/pc/ai_upper` 运行。`reproduce` 保存执行脚本副本，执行中的原件在仓库 `.tmp/body-6277a2e490`；不要把脚本 cwd 切到本目录。原版 Electron 运行产物只读，所有应用 home 另设 `/tmp`。

```bash
python3 .tmp/body-6277a2e490/shots.py
python3 .tmp/body-6277a2e490/quick-shots.py
python3 .tmp/body-6277a2e490/measure.py
python3 .tmp/body-6277a2e490/full.py
```

`full.py` 的完整 argv/env 在 `../test-command.json`；直接复跑的命令：

```bash
AI_UPPER_HOME=/tmp/ai-upper-body/.tmp/full-home \
TMPDIR=/home/agent/shared_workspace/pc/ai_upper/.tmp/body-6277a2e490 \
QT_QPA_PLATFORM=offscreen \
LD_LIBRARY_PATH=/home/agent/shared_workspace/pc/ai_upper/.tmp/wm/usr/lib/aarch64-linux-gnu \
PATH=/home/agent/shared_workspace/pc/ai_upper/.venv/bin:$PATH \
.venv/bin/python -m pytest -q --tb=short \
  --basetemp=/tmp/ai-upper-body/.tmp/full-pytest \
  --junitxml=docs/audit/body-6277a2e490/pytest.xml
```

原版捕获：`electron.py` 启动 Xvfb :185 + 真 Electron remote-debugging-port9346；`reference.mjs` 采集正文暗浅状态。七角色需实际空数据 home，`quick-reference.mjs` 采集；不要把这两个页面混成同一状态。调用时必须使用脚本中的同一个 Noto CJK fontconfig。运行日志 `electron*.log`、`*.launch.log`、`qml-*.log` 保存实际成功标记。原版端测量与截图使用 CDP，不构造替代页面。

`geometry-probe.py`：旧/控制布局路径。
`row-experiment.py`：0/1 Qt 边框、不同固定行高与padding控制。
`table-box-experiment.py`：后间距0/1/12与表格行距独立。
`outer-border-experiment.py`：两侧各加0/0.5/1的取整。
`cell-padding.py`：原生cell padding对基线的贡献。
`checkbox-paint.py` / `checkbox-shift.mjs`：Qt和真Electron原生checkbox相位控制；这些是实验图，不能充当原版页面基线。

所有 Qt 探针同样需要 `AI_UPPER_HOME=/tmp/ai-upper-body/.tmp/home QT_QPA_PLATFORM=offscreen LD_LIBRARY_PATH=$PWD/.tmp/wm/usr/lib/aarch64-linux-gnu .venv/bin/python <探针>`。源fixture和sha256在上一级fixture目录/fixture-manifest.json；冻结时间1795915200000。定向QML测试必须带 `/tmp` 下 basetemp，避免fixture覆盖home到仓库临时目录。
