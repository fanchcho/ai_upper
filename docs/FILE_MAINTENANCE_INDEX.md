# 逐文件中文维护索引

范围为 Git 跟踪文件；严格 JSON、许可证和类型标记在此记录，代码文件另外有中文维护说明。此表记录文件职责，不代表逐函数审计已经完成。

| 文件 | 职责与维护约束 | 说明位置 |
| --- | --- | --- |
| [.github/workflows/validate.yml](../.github/workflows/validate.yml) | 验证 develop 的宿主兼容与原生目标；headless 检查不代替签名公证和真实桌面验收。 | 文件内中文说明 |
| [.gitignore](../.gitignore) | 排除本机配置、缓存和产物；新增规则时确认不会隐藏应提交的源码。 | 文件内中文说明 |
| [.vscode/extensions.json](../.vscode/extensions.json) | 机器读取的 .vscode/extensions.json；保持合法 JSON，中文说明集中在本索引，避免插入非法注释。 | 索引说明；保持格式或许可 |
| [.vscode/launch.json](../.vscode/launch.json) | 机器读取的 .vscode/launch.json；保持合法 JSON，中文说明集中在本索引，避免插入非法注释。 | 索引说明；保持格式或许可 |
| [.vscode/settings.json](../.vscode/settings.json) | 机器读取的 .vscode/settings.json；保持合法 JSON，中文说明集中在本索引，避免插入非法注释。 | 索引说明；保持格式或许可 |
| [.vscode/tasks.json](../.vscode/tasks.json) | 机器读取的 .vscode/tasks.json；保持合法 JSON，中文说明集中在本索引，避免插入非法注释。 | 索引说明；保持格式或许可 |
| [README.md](../README.md) | 中文项目文档：README.md；历史评估和测试数字保留时间边界，不冒充当前结果。 | 索引说明；保持格式或许可 |
| [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md) | 中文项目文档：THIRD_PARTY_NOTICES.md；历史评估和测试数字保留时间边界，不冒充当前结果。 | 索引说明；保持格式或许可 |
| [app/pyproject.toml.example](../app/pyproject.toml.example) | 应用配置模板；复制到本地配置后修改产品信息与依赖，不直接硬编码个人环境。 | 文件内中文说明 |
| [app/src/application.py](../app/src/application.py) | 组装示例的 Model、Service、ViewModel 与 View；应用入口负责创建和释放对象图。 | 文件内中文说明 |
| [app/src/main.py](../app/src/main.py) | 启动示例应用；业务装配位于 application，避免入口复制生命周期逻辑。 | 文件内中文说明 |
| [app/src/mvvm/__init__.py](../app/src/mvvm/__init__.py) | 定义 app/src/mvvm 包的导出边界；保留导出对象身份，避免在包初始化时引入额外运行副作用。 | 文件内中文说明 |
| [app/src/mvvm/async_lifecycle.py](../app/src/mvvm/async_lifecycle.py) | 管理应用拥有的异步任务与关闭回调；并发关闭共享任务，等待者取消不应中断清理。 | 文件内中文说明 |
| [app/src/mvvm/core/__init__.py](../app/src/mvvm/core/__init__.py) | 定义 app/src/mvvm/core 包的导出边界；保留导出对象身份，避免在包初始化时引入额外运行副作用。 | 文件内中文说明 |
| [app/src/mvvm/core/base_view_model.py](../app/src/mvvm/core/base_view_model.py) | 提供 ViewModel 属性通知与资源释放基类；界面绑定只依赖通知协议。 | 文件内中文说明 |
| [app/src/mvvm/core/command.py](../app/src/mvvm/core/command.py) | 封装同步与异步命令及可执行状态；异步任务的取消与异常需由调用方观察。 | 文件内中文说明 |
| [app/src/mvvm/core/observable.py](../app/src/mvvm/core/observable.py) | 维护可观察属性及订阅回调；解除订阅是视图销毁时的必要步骤。 | 文件内中文说明 |
| [app/src/mvvm/models/__init__.py](../app/src/mvvm/models/__init__.py) | 定义 app/src/mvvm/models 包的导出边界；保留导出对象身份，避免在包初始化时引入额外运行副作用。 | 文件内中文说明 |
| [app/src/mvvm/models/about_model.py](../app/src/mvvm/models/about_model.py) | 保存关于窗口的展示数据；数据模型不依赖 Qt 窗口。 | 文件内中文说明 |
| [app/src/mvvm/models/base_model.py](../app/src/mvvm/models/base_model.py) | 提供示例业务模型；CAN、串口与 OTA 数据模型不能视为真实硬件通信实现。 | 文件内中文说明 |
| [app/src/mvvm/mvvm_application.py](../app/src/mvvm/mvvm_application.py) | 保存模型、视图和服务的注册关系；停止时逐项尝试清理并汇总失败。 | 文件内中文说明 |
| [app/src/mvvm/mvvm_bootstrap.py](../app/src/mvvm/mvvm_bootstrap.py) | 通过统一 Qt 适配层创建应用并运行事件循环；复用现存实例时保持对象归属。 | 文件内中文说明 |
| [app/src/mvvm/services/__init__.py](../app/src/mvvm/services/__init__.py) | 定义 app/src/mvvm/services 包的导出边界；保留导出对象身份，避免在包初始化时引入额外运行副作用。 | 文件内中文说明 |
| [app/src/mvvm/services/greeting.py](../app/src/mvvm/services/greeting.py) | 提供可注入的问候服务；业务服务不持有窗口或 ViewModel。 | 文件内中文说明 |
| [app/src/mvvm/view_models/__init__.py](../app/src/mvvm/view_models/__init__.py) | 定义 app/src/mvvm/view_models 包的导出边界；保留导出对象身份，避免在包初始化时引入额外运行副作用。 | 文件内中文说明 |
| [app/src/mvvm/view_models/main_vm.py](../app/src/mvvm/view_models/main_vm.py) | 把模型与服务转换为界面状态和命令；保持无 Qt 导入，便于独立测试。 | 文件内中文说明 |
| [app/src/mvvm/views/__init__.py](../app/src/mvvm/views/__init__.py) | 定义 app/src/mvvm/views 包的导出边界；保留导出对象身份，避免在包初始化时引入额外运行副作用。 | 文件内中文说明 |
| [app/src/mvvm/views/about_window.py](../app/src/mvvm/views/about_window.py) | 构造关于窗口并绑定状态；窗口关闭与释放时解除对应订阅。 | 文件内中文说明 |
| [app/src/mvvm/views/base_view.py](../app/src/mvvm/views/base_view.py) | 实现属性和命令绑定；双向绑定必须提供明确的读回路径。 | 文件内中文说明 |
| [app/src/mvvm/views/main_window.py](../app/src/mvvm/views/main_window.py) | 构造示例主窗口与按钮；业务动作通过 ViewModel 命令执行。 | 文件内中文说明 |
| [app/src/utils/__init__.py](../app/src/utils/__init__.py) | 定义 app/src/utils 包的导出边界；保留导出对象身份，避免在包初始化时引入额外运行副作用。 | 文件内中文说明 |
| [app/src/utils/paths.py](../app/src/utils/paths.py) | 区分源码开发与打包运行的资源路径；安装目录可能只读，不用于保存用户数据。 | 文件内中文说明 |
| [app/src/utils/qt_compat.py](../app/src/utils/qt_compat.py) | 延迟选择可用 Qt binding 并统一 Signal、Slot 与事件循环入口；不在导入适配模块时加载全部 Qt。 | 文件内中文说明 |
| [tests/app/test_app.py](../tests/app/test_app.py) | 验证示例应用入口；失败时先检查 fixture 与平台前提，不能通过删除断言掩盖回归。 | 文件内中文说明 |
| [tests/app/test_async_lifecycle.py](../tests/app/test_async_lifecycle.py) | 验证异步任务取消与资源关闭；失败时先检查 fixture 与平台前提，不能通过删除断言掩盖回归。 | 文件内中文说明 |
| [tests/tools/test_audit_regressions.py](../tests/tools/test_audit_regressions.py) | 验证既有审查问题的回归边界；失败时先检查 fixture 与平台前提，不能通过删除断言掩盖回归。 | 文件内中文说明 |
| [tests/app/test_mvvm.py](../tests/app/test_mvvm.py) | 验证属性、命令和容器的生命周期；失败时先检查 fixture 与平台前提，不能通过删除断言掩盖回归。 | 文件内中文说明 |
| [tests/app/test_mvvm_example.py](../tests/app/test_mvvm_example.py) | 验证Model 到窗口的装配与事件绑定；失败时先检查 fixture 与平台前提，不能通过删除断言掩盖回归。 | 文件内中文说明 |
| [tests/tools/test_optimization_fixes.py](../tests/tools/test_optimization_fixes.py) | 验证缓存、签名、发布和关闭流程的整改边界；失败时先检查 fixture 与平台前提，不能通过删除断言掩盖回归。 | 文件内中文说明 |
| [tests/app/test_qt_compat.py](../tests/app/test_qt_compat.py) | 验证Qt binding 延迟导入和统一接口；失败时先检查 fixture 与平台前提，不能通过删除断言掩盖回归。 | 文件内中文说明 |
| [tests/app/conftest.py](../tests/app/conftest.py) | 为测试提供统一导入路径和假 Qt fixture；假对象验证装配，不能替代真实平台运行。 | 文件内中文说明 |
| [docs/ARCHITECTURE.md](../docs/ARCHITECTURE.md) | 中文项目文档：docs/ARCHITECTURE.md；历史评估和测试数字保留时间边界，不冒充当前结果。 | 索引说明；保持格式或许可 |
| [docs/CONFIGURATION_REFERENCE.md](../docs/CONFIGURATION_REFERENCE.md) | 中文项目文档：docs/CONFIGURATION_REFERENCE.md；历史评估和测试数字保留时间边界，不冒充当前结果。 | 索引说明；保持格式或许可 |
| [docs/DEVELOPMENT_GUIDE.md](../docs/DEVELOPMENT_GUIDE.md) | 中文项目文档：docs/DEVELOPMENT_GUIDE.md；历史评估和测试数字保留时间边界，不冒充当前结果。 | 索引说明；保持格式或许可 |
| [docs/RELEASE_AND_ASYNC.md](../docs/RELEASE_AND_ASYNC.md) | 中文项目文档：docs/RELEASE_AND_ASYNC.md；历史评估和测试数字保留时间边界，不冒充当前结果。 | 索引说明；保持格式或许可 |
| [launcher/CMakeLists.txt](../launcher/CMakeLists.txt) | 配置 launcher 编译、平台库与嵌入源码；Windows 运行库和子系统必须与发布契约一致。 | 文件内中文说明 |
| [launcher/CMakePresets.json](../launcher/CMakePresets.json) | 机器读取的 launcher/CMakePresets.json；保持合法 JSON，中文说明集中在本索引，避免插入非法注释。 | 索引说明；保持格式或许可 |
| [launcher/src/AiUpper.cpp](../launcher/src/AiUpper.cpp) | 定位运行时、认证应用归档、注册合并模块并启动 CPython；解释器初始化前的失败需走原生诊断。 | 文件内中文说明 |
| [launcher/src/AiUpper.h](../launcher/src/AiUpper.h) | 声明 launcher 统一入口；参数采用 UTF-8，返回值传递应用或启动错误状态。 | 文件内中文说明 |
| [launcher/src/egg_bundles.h](../launcher/src/egg_bundles.h) | 在 CPython 初始化前认证并提取合并 bundle；校验成员范围和归档结构后才交给加载器。 | 文件内中文说明 |
| [launcher/src/main.cpp](../launcher/src/main.cpp) | 适配操作系统进程入口；Windows 宽字符参数转换后再进入公共 launcher。 | 文件内中文说明 |
| [launcher/src/sha3.h](../launcher/src/sha3.h) | 实现与 Python SHAKE-256 对齐的 Keccak 运算；当前目标为小端平台，修改时必须对照协议测试向量。 | 文件内中文说明 |
| [pytest.ini](../pytest.ini) | 统一收集构建器与示例测试；需要真实构建的 E2E 由环境变量显式启用。 | 文件内中文说明 |
| [tests/tools/test_build_tool_compat.py](../tests/tools/test_build_tool_compat.py) | 验证宿主版本、平台工具链和 CLI 配置契约；失败时先检查 fixture 与平台前提，不能通过删除断言掩盖回归。 | 文件内中文说明 |
| [tests/tools/builder/test_cache_leases.py](../tests/tools/builder/test_cache_leases.py) | 验证真实 C++ 缓存租约和淘汰行为；失败时先检查 fixture 与平台前提，不能通过删除断言掩盖回归。 | 文件内中文说明 |
| [tests/tools/test_cython_dependencies.py](../tests/tools/test_cython_dependencies.py) | 验证外部声明变更与增量输出一致性；失败时先检查 fixture 与平台前提，不能通过删除断言掩盖回归。 | 文件内中文说明 |
| [tests/tools/test_doctor.py](../tests/tools/test_doctor.py) | 验证构建环境诊断；失败时先检查 fixture 与平台前提，不能通过删除断言掩盖回归。 | 文件内中文说明 |
| [tests/tools/test_e2e_local.py](../tests/tools/test_e2e_local.py) | 验证本机 runtime 与 wheel 的完整打包及迁移启动；失败时先检查 fixture 与平台前提，不能通过删除断言掩盖回归。 | 文件内中文说明 |
| [tests/tools/test_egg.py](../tests/tools/test_egg.py) | 验证归档认证、读取和缓存安全边界；失败时先检查 fixture 与平台前提，不能通过删除断言掩盖回归。 | 文件内中文说明 |
| [tests/tools/test_incremental_build.py](../tests/tools/test_incremental_build.py) | 验证Cython 与原生编译的增量命中及失效；失败时先检查 fixture 与平台前提，不能通过删除断言掩盖回归。 | 文件内中文说明 |
| [tests/tools/builder/test_launcher_deployment.py](../tests/tools/builder/test_launcher_deployment.py) | 验证launcher 部署和路径定位；失败时先检查 fixture 与平台前提，不能通过删除断言掩盖回归。 | 文件内中文说明 |
| [tests/tools/test_release.py](../tests/tools/test_release.py) | 验证安装包生成、签名、公证及发布边界；失败时先检查 fixture 与平台前提，不能通过删除断言掩盖回归。 | 文件内中文说明 |
| [tests/tools/builder/test_memimporter_lifetime.py](../tests/tools/builder/test_memimporter_lifetime.py) | 编译原生探针验证内存模块释放顺序、引用计数及序号导出边界。 | 文件内中文说明 |
| [tests/tools/test_manifest.py](../tests/tools/test_manifest.py) | 验证清单摘要和文件覆盖；失败时先检查 fixture 与平台前提，不能通过删除断言掩盖回归。 | 文件内中文说明 |
| [tests/tools/test_merged_build.py](../tests/tools/test_merged_build.py) | 验证多模块合并及注册符号；失败时先检查 fixture 与平台前提，不能通过删除断言掩盖回归。 | 文件内中文说明 |
| [tests/tools/test_native_deployment.py](../tests/tools/test_native_deployment.py) | 验证原生库闭包、架构和重定位；失败时先检查 fixture 与平台前提，不能通过删除断言掩盖回归。 | 文件内中文说明 |
| [tests/tools/test_package.py](../tests/tools/test_package.py) | 验证候选目录组装和发布替换；失败时先检查 fixture 与平台前提，不能通过删除断言掩盖回归。 | 文件内中文说明 |
| [tests/tools/test_pbs.py](../tests/tools/test_pbs.py) | 验证PBS 资产选择及 SDK 布局；失败时先检查 fixture 与平台前提，不能通过删除断言掩盖回归。 | 文件内中文说明 |
| [tests/tools/test_config.py](../tests/tools/test_config.py) | 验证应用配置默认值与校验；失败时先检查 fixture 与平台前提，不能通过删除断言掩盖回归。 | 文件内中文说明 |
| [tests/tools/test_qt_prune.py](../tests/tools/test_qt_prune.py) | 验证Qt 模块、插件和运行库裁剪；失败时先检查 fixture 与平台前提，不能通过删除断言掩盖回归。 | 文件内中文说明 |
| [tests/tools/builder/test_startup_bytecode.py](../tests/tools/builder/test_startup_bytecode.py) | 验证目标标准库字节码预编译；失败时先检查 fixture 与平台前提，不能通过删除断言掩盖回归。 | 文件内中文说明 |
| [tests/tools/test_wheels.py](../tests/tools/test_wheels.py) | 验证wheel 解包、路径安全与导入发现；失败时先检查 fixture 与平台前提，不能通过删除断言掩盖回归。 | 文件内中文说明 |
| [tests/tools/test_trim.py](../tests/tools/test_trim.py) | 验证删除规则、keep 优先级及裁剪预设；失败时先检查 fixture 与平台前提，不能通过删除断言掩盖回归。 | 文件内中文说明 |
| [tests/tools/test_verify.py](../tests/tools/test_verify.py) | 验证静态检查及目标运行时 smoke；失败时先检查 fixture 与平台前提，不能通过删除断言掩盖回归。 | 文件内中文说明 |
| [tools/__init__.py](../tools/__init__.py) | 定义 tools 包的导出边界；保留导出对象身份，避免在包初始化时引入额外运行副作用。 | 文件内中文说明 |
| [tools/build.py](../tools/build.py) | 解析构建命令并协调候选包验证、签名与发布；构建写入使用工作区互斥。 | 文件内中文说明 |
| [tools/desktop_probe.py](../tools/desktop_probe.py) | 在指定真实 Qt 平台测量窗口 exposed 并保存截图；不得把 offscreen 当成物理显示延迟。 | 文件内中文说明 |
| [tools/builder/__init__.py](../tools/builder/__init__.py) | 定义 tools/builder 包的导出边界；保留导出对象身份，避免在包初始化时引入额外运行副作用。 | 文件内中文说明 |
| [tools/builder/_vendor/__init__.py](../tools/builder/_vendor/__init__.py) | 定义 tools/builder/_vendor 包的导出边界；保留导出对象身份，避免在包初始化时引入额外运行副作用。 | 文件内中文说明 |
| [tools/builder/_vendor/tomli/__init__.py](../tools/builder/_vendor/tomli/__init__.py) | 定义 tools/builder/_vendor/tomli 包的导出边界；保留导出对象身份，避免在包初始化时引入额外运行副作用。 | 文件内中文说明 |
| [tools/builder/_vendor/tomli/_parser.py](../tools/builder/_vendor/tomli/_parser.py) | 解析 TOML 文档并报告语法错误；此文件随 tomli 上游维护，保留版权与兼容行为。 | 文件内中文说明 |
| [tools/builder/_vendor/tomli/_re.py](../tools/builder/_vendor/tomli/_re.py) | 解析 TOML 日期、时间和数字的正则匹配；保持时区与浮点解析的上游语义。 | 文件内中文说明 |
| [tools/builder/_vendor/tomli/_types.py](../tools/builder/_vendor/tomli/_types.py) | 定义 TOML 解析器的内部类型别名；不增加运行时业务依赖。 | 文件内中文说明 |
| [tools/builder/_vendor/tomli/py.typed](../tools/builder/_vendor/tomli/py.typed) | PEP 561 类型标记，必须保留原文件内容。 | 索引说明；保持格式或许可 |
| [tools/builder/appdir.py](../tools/builder/appdir.py) | 在配置导入前确定应用根目录；支持命令行、环境变量和默认示例路径。 | 文件内中文说明 |
| [tools/builder/compat.py](../tools/builder/compat.py) | 适配宿主 Python 的标准库差异；宿主版本与被打包的目标 Python 版本独立。 | 文件内中文说明 |
| [tools/builder/config.py](../tools/builder/config.py) | 把应用 TOML 转为目标平台、ABI、路径和有效构建选项；路径以选定应用根为准。 | 文件内中文说明 |
| [tools/builder/egg.py](../tools/builder/egg.py) | 生成认证归档及加载器配置；打包内嵌密钥仅增加读取成本，不能承担授权安全。 | 文件内中文说明 |
| [tools/builder/egg_loader.py](../tools/builder/egg_loader.py) | 验证并加载应用归档；缓存需校验内容并持有租约，防止运行实例被淘汰。 | 文件内中文说明 |
| [tools/builder/fs.py](../tools/builder/fs.py) | 复制、散列、退役构建目录和工作区互斥锁。 | 文件内中文说明 |
| [tools/builder/release.py](../tools/builder/release.py) | 生成 Linux 安装包并签署 Windows/macOS 发布产物；扩展签名须先于归档。 | 文件内中文说明 |
| [tools/builder/input_lock.py](../tools/builder/input_lock.py) | 记录和检查 runtime、SDK 与 wheel 输入；依赖可重放不等于产物字节级可复现。 | 文件内中文说明 |
| [tools/builder/manifest.py](../tools/builder/manifest.py) | 生成运行时清单及构建来源信息，验证摘要与路径边界。 | 文件内中文说明 |
| [tools/builder/native/__init__.py](../tools/builder/native/__init__.py) | 定义 tools/builder/native 包的导出边界；保留导出对象身份，避免在包初始化时引入额外运行副作用。 | 文件内中文说明 |
| [tools/builder/native/bundle.py](../tools/builder/native/bundle.py) | 补齐原生依赖闭包并重定位加载路径；只操作候选目录，保留平台系统库边界。 | 文件内中文说明 |
| [tools/builder/native/deps.py](../tools/builder/native/deps.py) | 解析 PE、ELF、Mach-O 依赖并解析加载路径；缺失非系统库时必须给出可定位错误。 | 文件内中文说明 |
| [tools/builder/native/inspect.py](../tools/builder/native/inspect.py) | 按文件头识别原生格式与架构；不能只凭扩展名判断动态库。 | 文件内中文说明 |
| [tools/builder/net.py](../tools/builder/net.py) | 下载公开构建输入并处理可重试错误；日志与公开请求不应携带账户凭据。 | 文件内中文说明 |
| [tools/builder/package.py](../tools/builder/package.py) | 构建 launcher、组装候选包并生成发布清单；验证与发布替换由上层顺序协调。 | 文件内中文说明 |
| [tools/builder/pbs.py](../tools/builder/pbs.py) | 解析 PBS 运行时和 SDK 资产并验证解包布局；宿主工具与目标产物不可混用。 | 文件内中文说明 |
| [tools/builder/application_build.py](../tools/builder/application_build.py) | 执行 Cython 转换、原生编译和应用暂存；缓存键覆盖内容输入，依赖文件用于跟踪外部声明。 | 文件内中文说明 |
| [tools/builder/qt_prune.py](../tools/builder/qt_prune.py) | 根据应用导入与显式配置裁剪 Qt 负载；动态导入与 QML 插件需显式保留。 | 文件内中文说明 |
| [tools/builder/runtime.py](../tools/builder/runtime.py) | 选择 runtime 提供方并准备目标解释器；只裁剪复制树，不破坏共享原始 runtime。 | 文件内中文说明 |
| [tools/builder/wheels.py](../tools/builder/wheels.py) | 按目标 ABI 获取 wheel 并安装到暂存目录；跨目标宿主 marker 求值存在边界。 | 文件内中文说明 |
| [tools/builder/toolchain.py](../tools/builder/toolchain.py) | 选择原生 MSVC、Unix 或 Zig 工具链；编译器架构与目标 Python ABI 必须一致。 | 文件内中文说明 |
| [tools/builder/trim.py](../tools/builder/trim.py) | 应用声明式删除与保留规则；keep 优先，预计算祖先集合避免重复扫描子树。 | 文件内中文说明 |
| [tools/builder/vendor/memimporter/MIT-License.txt](../tools/builder/vendor/memimporter/MIT-License.txt) | 第三方 MIT 许可原文，不翻译替换法律文本。 | 索引说明；保持格式或许可 |
| [tools/builder/vendor/memimporter/MPL2-License.txt](../tools/builder/vendor/memimporter/MPL2-License.txt) | 第三方 MPL 2.0 许可原文，不翻译替换法律文本。 | 索引说明；保持格式或许可 |
| [tools/builder/vendor/memimporter/MemoryModule.c](../tools/builder/vendor/memimporter/MemoryModule.c) | 在 Windows 内存中映射 PE 镜像并处理重定位、导入和资源；第三方实现保留 MPL 原文与出处。 | 文件内中文说明 |
| [tools/builder/vendor/memimporter/MemoryModule.h](../tools/builder/vendor/memimporter/MemoryModule.h) | 声明内存 PE 加载器句柄和回调；加载与释放必须使用配对接口，遵守上游许可。 | 文件内中文说明 |
| [tools/builder/vendor/memimporter/MyLoadLibrary.c](../tools/builder/vendor/memimporter/MyLoadLibrary.c) | 把系统 DLL 与内存 DLL 统一为加载接口；链表引用计数负责共享模块的释放时机。 | 文件内中文说明 |
| [tools/builder/vendor/memimporter/MyLoadLibrary.h](../tools/builder/vendor/memimporter/MyLoadLibrary.h) | 声明混合 DLL 加载入口；参数和句柄类型必须与 C 实现保持 ABI 一致。 | 文件内中文说明 |
| [tools/builder/vendor/memimporter/_memimporter.c](../tools/builder/vendor/memimporter/_memimporter.c) | 桥接 CPython 扩展导入与内存 DLL 加载；涉及解释器内部接口，升级 Python 时需原生回归。 | 文件内中文说明 |
| [tools/builder/vendor/memimporter/actctx.c](../tools/builder/vendor/memimporter/actctx.c) | 保存并激活 Windows DLL 的激活上下文；扩展加载后恢复原上下文，避免串扰。 | 文件内中文说明 |
| [tools/builder/vendor/memimporter/actctx.h](../tools/builder/vendor/memimporter/actctx.h) | 声明激活上下文函数指针及共享状态；运行时检查可用性后才调用系统 API。 | 文件内中文说明 |
| [tools/builder/verify.py](../tools/builder/verify.py) | 检查清单、架构与依赖并执行目标 import 和 launcher smoke；成功范围以实际运行步骤为准。 | 文件内中文说明 |
| [tools/requirements.txt](../tools/requirements.txt) | 构建工具的 Python 依赖约束；目标应用依赖由应用配置独立声明。 | 文件内中文说明 |
| [docs/COMMENTING_GUIDE.md](../docs/COMMENTING_GUIDE.md) | 中文注释格式、所有权与验证规则。 | 文件内说明 |
| [docs/FILE_MAINTENANCE_INDEX.md](../docs/FILE_MAINTENANCE_INDEX.md) | 全文件维护说明索引；新增文件时同步登记。 | 文件内说明 |
| [tools/check_comments.py](../tools/check_comments.py) | 只读检查代码中文说明与索引覆盖；不能替代语义审查。 | 文件内说明 |
| [tests/tools/test_cli_lock_help.py](../tests/tools/test_cli_lock_help.py) | 验证构建占锁时帮助查询仍可用。 | 文件内说明 |

## 产品扩展与既有资源

| 文件 | 职责 | 维护依据 |
| --- | --- | --- |
| [app/assets/fonts/NotoColorEmoji.ttf](../app/assets/fonts/NotoColorEmoji.ttf) | 产品运行资源，随发行包复制并验证 | 随对应职责变更维护 |
| [app/assets/fonts/OFL.txt](../app/assets/fonts/OFL.txt) | 产品运行资源，随发行包复制并验证 | 随对应职责变更维护 |
| [app/assets/fonts/README.md](../app/assets/fonts/README.md) | 产品运行资源，随发行包复制并验证 | 随对应职责变更维护 |
| [app/assets/humation/README.md](../app/assets/humation/README.md) | 产品运行资源，随发行包复制并验证 | 随对应职责变更维护 |
| [app/assets/humation/assets-humation-1-LICENSE.md](../app/assets/humation/assets-humation-1-LICENSE.md) | 产品运行资源，随发行包复制并验证 | 随对应职责变更维护 |
| [app/assets/humation/core-LICENSE.md](../app/assets/humation/core-LICENSE.md) | 产品运行资源，随发行包复制并验证 | 随对应职责变更维护 |
| [app/assets/humation/runtime.js](../app/assets/humation/runtime.js) | 产品运行资源，随发行包复制并验证 | 随对应职责变更维护 |
| [app/assets/personas/general.md](../app/assets/personas/general.md) | 产品运行资源，随发行包复制并验证 | 随对应职责变更维护 |
| [app/assets/personas/xiaomajiang.md](../app/assets/personas/xiaomajiang.md) | 产品运行资源，随发行包复制并验证 | 随对应职责变更维护 |
| [app/requirements.txt](../app/requirements.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/demo_application.py](../app/src/demo_application.py) | 演示用的第二个装配处：复用 AiUpperApplication 的全部装配，只多注册一个示例页。 | 随对应职责变更维护 |
| [app/src/locale_runtime.py](../app/src/locale_runtime.py) | Language selection shared by legacy widgets, services and build commands. | 随对应职责变更维护 |
| [app/src/locales/__init__.py](../app/src/locales/__init__.py) | Deva language resources, with native UI additions under native.*. | 随对应职责变更维护 |
| [app/src/locales/en.json](../app/src/locales/en.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/locales/zh-CN.json](../app/src/locales/zh-CN.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/markdown/__init__.py](../app/src/markdown/__init__.py) | Markdown → QTextDocument 的正文层。 | 随对应职责变更维护 |
| [app/src/markdown/body.py](../app/src/markdown/body.py) | 正文文档对象：一份 ``QTextDocument`` + 代码高亮 + 主题 + 宽度。 | 随对应职责变更维护 |
| [app/src/markdown/broken_image.py](../app/src/markdown/broken_image.py) | Deva's Chromium broken-image resource, used by its default ReactMarkdown img. | 随对应职责变更维护 |
| [app/src/markdown/cache.py](../app/src/markdown/cache.py) | GUI-owned display snapshots. No QTextDocument crosses a thread boundary. | 随对应职责变更维护 |
| [app/src/markdown/document.py](../app/src/markdown/document.py) | Markdown → ``QTextDocument``：正文层唯一的渲染器。 | 随对应职责变更维护 |
| [app/src/markdown/highlight.py](../app/src/markdown/highlight.py) | 代码块语法高亮：``QSyntaxHighlighter`` + 原版 highlight.js 配色。 | 随对应职责变更维护 |
| [app/src/markdown/parser.py](../app/src/markdown/parser.py) | CommonMark 子集的解析器：块级结构与行内标记，产出与 Qt 无关的纯数据树。 | 随对应职责变更维护 |
| [app/src/markdown/prepare.py](../app/src/markdown/prepare.py) | Build rich text privately and transfer ownership to the GUI thread. | 随对应职责变更维护 |
| [app/src/markdown/viewport.py](../app/src/markdown/viewport.py) | Local viewports for overflowing code in the shared QML text document. | 随对应职责变更维护 |
| [app/src/mvvm/models/chat_models.py](../app/src/mvvm/models/chat_models.py) | Deva 对话数据模型（pydantic）。 | 随对应职责变更维护 |
| [app/src/mvvm/services/anthropic_provider.py](../app/src/mvvm/services/anthropic_provider.py) | Anthropic Messages API 适配器：手写 SSE → 归一化 StreamEvent，不引 SDK。 | 随对应职责变更维护 |
| [app/src/mvvm/services/attachments.py](../app/src/mvvm/services/attachments.py) | 附件服务：附件白名单 + 发送时把授权过的文件读成内容块。 | 随对应职责变更维护 |
| [app/src/mvvm/services/avatar_image.py](../app/src/mvvm/services/avatar_image.py) | 头像图片落盘：`data URI` ↔ `<dir>/<name>.<webp / png / jpg>`（Deva `services/avatar-image.ts`）。 | 随对应职责变更维护 |
| [app/src/mvvm/services/channel_push.py](../app/src/mvvm/services/channel_push.py) | Outbound Feishu cards and encrypted RFC8291 Web Push (deva remote adapters). | 随对应职责变更维护 |
| [app/src/mvvm/services/chat_session_store.py](../app/src/mvvm/services/chat_session_store.py) | 会话持久化：一对话一文件 + 轻量索引。 | 随对应职责变更维护 |
| [app/src/mvvm/services/checkpoint_recovery.py](../app/src/mvvm/services/checkpoint_recovery.py) | Recover durable tool intents without replaying uncertain side effects. | 随对应职责变更维护 |
| [app/src/mvvm/services/compaction.py](../app/src/mvvm/services/compaction.py) | 上下文压缩：把较早的对话写成摘要，此后模型只看「摘要 + 近期原文」。 | 随对应职责变更维护 |
| [app/src/mvvm/services/context_window.py](../app/src/mvvm/services/context_window.py) | 上下文窗口与输出上限（纯函数，主进程压缩触发与界面展示共用）。 | 随对应职责变更维护 |
| [app/src/mvvm/services/deliverables.py](../app/src/mvvm/services/deliverables.py) | 交付卡（`present_files`）的后端：查看文件信息 / 缩略图 / 用默认应用打开 / 在文件夹中显示。 | 随对应职责变更维护 |
| [app/src/mvvm/services/effort.py](../app/src/mvvm/services/effort.py) | 思考等级（effort）与模型能力表。 | 随对应职责变更维护 |
| [app/src/mvvm/services/extension_runtime.py](../app/src/mvvm/services/extension_runtime.py) | Persistent MCP discovery sessions for the disk-backed extensions settings page. | 随对应职责变更维护 |
| [app/src/mvvm/services/extension_settings.py](../app/src/mvvm/services/extension_settings.py) | Disk-backed extension detail operations; never return secret values to QML. | 随对应职责变更维护 |
| [app/src/mvvm/services/fake_provider.py](../app/src/mvvm/services/fake_provider.py) | 离线假 provider：不联网、不需要密钥，用来跑通「发送 → 回复 → 工具调用」全链路。 | 随对应职责变更维护 |
| [app/src/mvvm/services/feishu_inbound.py](../app/src/mvvm/services/feishu_inbound.py) | Feishu long connection protocol, matching the original SDK Frame wire schema. | 随对应职责变更维护 |
| [app/src/mvvm/services/feishu_onboard.py](../app/src/mvvm/services/feishu_onboard.py) | Feishu registerApp device authorization, matching the original SDK protocol. | 随对应职责变更维护 |
| [app/src/mvvm/services/git_service.py](../app/src/mvvm/services/git_service.py) | Git 面板：deva `git:*` 25 个通道的 Python 对位（常用操作完整，远程写操作同 git 语义）。 | 随对应职责变更维护 |
| [app/src/mvvm/services/glob_match.py](../app/src/mvvm/services/glob_match.py) | glob 编译、`.gitignore` 分层与目录遍历。 | 随对应职责变更维护 |
| [app/src/mvvm/services/http_client.py](../app/src/mvvm/services/http_client.py) | 统一出站 HTTP：代理、超时、取消、网络错误解释。 | 随对应职责变更维护 |
| [app/src/mvvm/services/humation.py](../app/src/mvvm/services/humation.py) | Bundled original Humation 1.0.3, evaluated by Qt (no Node at runtime). | 随对应职责变更维护 |
| [app/src/mvvm/services/image_prep.py](../app/src/mvvm/services/image_prep.py) | 工具结果里的图片整形：按魔数识别、必要时缩放 / 转码到可发送的 ImagePart。 | 随对应职责变更维护 |
| [app/src/mvvm/services/mcp_runtime.py](../app/src/mvvm/services/mcp_runtime.py) | MCP tools for the desktop worker: stdio and Streamable HTTP. | 随对应职责变更维护 |
| [app/src/mvvm/services/members.py](../app/src/mvvm/services/members.py) | Role mentions create persistent per-conversation members and dispatch real turns. | 随对应职责变更维护 |
| [app/src/mvvm/services/memory_store.py](../app/src/mvvm/services/memory_store.py) | 角色记忆 v2：`<AI_UPPER_HOME>/deva/personas/memory/<persona>.json`（deva memory.ts）。 | 随对应职责变更维护 |
| [app/src/mvvm/services/model_resolve.py](../app/src/mvvm/services/model_resolve.py) | 模型引用解析：`"providerId:modelId"` → 可发请求的三元组。 | 随对应职责变更维护 |
| [app/src/mvvm/services/model_view.py](../app/src/mvvm/services/model_view.py) | 对话记录里「模型实际看到的部分」。 | 随对应职责变更维护 |
| [app/src/mvvm/services/office_text.py](../app/src/mvvm/services/office_text.py) | 从 Office Open XML（.docx / .xlsx / .pptx）里取出纯文字。 | 随对应职责变更维护 |
| [app/src/mvvm/services/openai_provider.py](../app/src/mvvm/services/openai_provider.py) | OpenAI Chat Completions 风味适配器（兼容 DeepSeek / Moonshot / 智谱 / Qwen / Ollama 等）。 | 随对应职责变更维护 |
| [app/src/mvvm/services/persona_store.py](../app/src/mvvm/services/persona_store.py) | 角色（Personas）服务：读写 `<数据目录>/personas/<id>.md`（缺省 `~/.ai_upper`），格式与 Deva `services/personas.ts` 一致。 | 随对应职责变更维护 |
| [app/src/mvvm/services/phone_cards.py](../app/src/mvvm/services/phone_cards.py) | Phone decisions consume the same persisted requests as desktop interaction cards. | 随对应职责变更维护 |
| [app/src/mvvm/services/phone_files.py](../app/src/mvvm/services/phone_files.py) | Download only recorded deliverables; never accept a client supplied path. | 随对应职责变更维护 |
| [app/src/mvvm/services/phone_lan.py](../app/src/mvvm/services/phone_lan.py) | Serve mobile assets and /ws on one LAN TCP port, using Qt's WS upgrade. | 随对应职责变更维护 |
| [app/src/mvvm/services/phone_relay.py](../app/src/mvvm/services/phone_relay.py) | Original relay open/msg/close envelopes; payloads stay end-to-end encrypted. | 随对应职责变更维护 |
| [app/src/mvvm/services/phone_sessions.py](../app/src/mvvm/services/phone_sessions.py) | Authenticated phone text conversations backed by the real ChatHost/store. | 随对应职责变更维护 |
| [app/src/mvvm/services/phone_tasks.py](../app/src/mvvm/services/phone_tasks.py) | Original mobile task list/details and pause/resume/run/delete actions. | 随对应职责变更维护 |
| [app/src/mvvm/services/phone_uploads.py](../app/src/mvvm/services/phone_uploads.py) | Device-owned upload staging, matching remote/web/files.ts. | 随对应职责变更维护 |
| [app/src/mvvm/services/plugin_identity.py](../app/src/mvvm/services/plugin_identity.py) | Shared deva identities; session overrides never rewrite the shared default. | 随对应职责变更维护 |
| [app/src/mvvm/services/plugin_interactions.py](../app/src/mvvm/services/plugin_interactions.py) | Persisted local approvals/questions. Only an explicit answer authorizes work. | 随对应职责变更维护 |
| [app/src/mvvm/services/plugin_layout.py](../app/src/mvvm/services/plugin_layout.py) | One-time legacy layout migration; existing shared values always win. | 随对应职责变更维护 |
| [app/src/mvvm/services/plugin_settings.py](../app/src/mvvm/services/plugin_settings.py) | Desktop equivalents for scoped plugin settings. Secrets never enter public views. | 随对应职责变更维护 |
| [app/src/mvvm/services/provider_gateway.py](../app/src/mvvm/services/provider_gateway.py) | Provider 抽象层：归一化的请求/事件类型 + 流式接口。 | 随对应职责变更维护 |
| [app/src/mvvm/services/provider_headers.py](../app/src/mvvm/services/provider_headers.py) | 服务商的自定义请求头（对齐 Deva `shared/provider-headers.ts`）。 | 随对应职责变更维护 |
| [app/src/mvvm/services/provider_registry.py](../app/src/mvvm/services/provider_registry.py) | 服务商注册表：把 `ResolvedModel` 变成**能真正发请求的适配器**，并统一请求头与模型清单探针。 | 随对应职责变更维护 |
| [app/src/mvvm/services/provider_setup.py](../app/src/mvvm/services/provider_setup.py) | 服务商装配：把 config.json、密钥库与模型引用解析接成「本轮要用的 provider」。 | 随对应职责变更维护 |
| [app/src/mvvm/services/qr_image.py](../app/src/mvvm/services/qr_image.py) | QR PNG data URI without an external executable (MIT Nayuki encoder). | 随对应职责变更维护 |
| [app/src/mvvm/services/remote_bots.py](../app/src/mvvm/services/remote_bots.py) | Persistent remote bot management; Telegram ownership linking and private chats. | 随对应职责变更维护 |
| [app/src/mvvm/services/repetition.py](../app/src/mvvm/services/repetition.py) | 复读检测：模型输出里是否有「同一段内容原样连续重复」的区域。 | 随对应职责变更维护 |
| [app/src/mvvm/services/responses_provider.py](../app/src/mvvm/services/responses_provider.py) | OpenAI Responses API 适配器（`POST {baseURL}/responses`，`stream: true`）。 | 随对应职责变更维护 |
| [app/src/mvvm/services/rewind.py](../app/src/mvvm/services/rewind.py) | File checkpoints and user initiated rewind; paths only come from tool records. | 随对应职责变更维护 |
| [app/src/mvvm/services/scheduled_tasks.py](../app/src/mvvm/services/scheduled_tasks.py) | Persistent once/cron tasks (deva tasks.ts, schedule.ts, scheduler.ts). | 随对应职责变更维护 |
| [app/src/mvvm/services/secrets_crypto.py](../app/src/mvvm/services/secrets_crypto.py) | 加密原语：AES-256-GCM 与口令派生。 | 随对应职责变更维护 |
| [app/src/mvvm/services/secrets_vault.py](../app/src/mvvm/services/secrets_vault.py) | 密钥安全存储：操作系统钥匙串优先，不可用时退到「加密文件」。 | 随对应职责变更维护 |
| [app/src/mvvm/services/settings_models.py](../app/src/mvvm/services/settings_models.py) | 设置页「模型 / 关于」两页的数据投影（QML 只负责画，判据都在这里）。 | 随对应职责变更维护 |
| [app/src/mvvm/services/settings_service.py](../app/src/mvvm/services/settings_service.py) | 应用配置：明文 `config.json`，顶层浅合并。 | 随对应职责变更维护 |
| [app/src/mvvm/services/single_instance.py](../app/src/mvvm/services/single_instance.py) | Per-data-directory process lock and activation (deva main/index.ts:276). | 随对应职责变更维护 |
| [app/src/mvvm/services/skill_store.py](../app/src/mvvm/services/skill_store.py) | 技能（Skills）服务：读 `~/.deva/skills/<id>/SKILL.md`，格式与 Deva `services/skills.ts` 一致。 | 随对应职责变更维护 |
| [app/src/mvvm/services/sse.py](../app/src/mvvm/services/sse.py) | SSE 分帧 + 空闲看门狗。 | 随对应职责变更维护 |
| [app/src/mvvm/services/system_proxy.py](../app/src/mvvm/services/system_proxy.py) | Resolve native system/PAC routes without executing PAC inside the UI process. | 随对应职责变更维护 |
| [app/src/mvvm/services/task_decision.py](../app/src/mvvm/services/task_decision.py) | Original task-decision.ts -> decision.ts Jev gate, non-streaming HTTP. | 随对应职责变更维护 |
| [app/src/mvvm/services/todos.py](../app/src/mvvm/services/todos.py) | 待办清单：`todo_write` 工具的快照日志与折叠视图。 | 随对应职责变更维护 |
| [app/src/mvvm/services/tool_checkpoint.py](../app/src/mvvm/services/tool_checkpoint.py) | Durable tool result journal. Interrupted side effects are never retried. | 随对应职责变更维护 |
| [app/src/mvvm/services/tool_policy.py](../app/src/mvvm/services/tool_policy.py) | 工具权限判定（allow / deny）：纯函数，无 IO、无 Qt，可单测。 | 随对应职责变更维护 |
| [app/src/mvvm/services/tool_results.py](../app/src/mvvm/services/tool_results.py) | 工具结果的两处落盘形态：`tool_result` 消息，与 `todo_write` 的会话边车应用。 | 随对应职责变更维护 |
| [app/src/mvvm/services/tool_runtime.py](../app/src/mvvm/services/tool_runtime.py) | 工具层：声明、执行与结果。 | 随对应职责变更维护 |
| [app/src/mvvm/services/transcript_parts.py](../app/src/mvvm/services/transcript_parts.py) | 落盘消息 → 展示形态的共用判据：附件贴片、图片 ref、交付卡行。 | 随对应职责变更维护 |
| [app/src/mvvm/services/transport.py](../app/src/mvvm/services/transport.py) | HTTP 传输层抽象：真实实现走 httpx，测试用离线假传输喂字节。 | 随对应职责变更维护 |
| [app/src/mvvm/services/tray.py](../app/src/mvvm/services/tray.py) | 系统托盘与回复通知（deva apps/desktop/src/main/index.ts:235-272、reply-notify.ts:15-80）。 | 随对应职责变更维护 |
| [app/src/mvvm/services/web_pairing.py](../app/src/mvvm/services/web_pairing.py) | Local browser pairing: original remote-crypto.ts transcript and ordered frames. | 随对应职责变更维护 |
| [app/src/mvvm/services/workspace_guard.py](../app/src/mvvm/services/workspace_guard.py) | 工作区路径守卫：受信根 + 真实路径越界拒绝。 | 随对应职责变更维护 |
| [app/src/mvvm/view_models/chat_sessions_vm.py](../app/src/mvvm/view_models/chat_sessions_vm.py) | 会话列表 ViewModel：左侧栏的会话清单与操作（新建 / 切换 / 改名 / 删除 / 归档）。 | 随对应职责变更维护 |
| [app/src/mvvm/view_models/chat_vm.py](../app/src/mvvm/view_models/chat_vm.py) | 聊天 ViewModel：把「发一条消息」串成 会话 → provider → 工具 → 持久化 的完整回合。 | 随对应职责变更维护 |
| [app/src/mvvm/view_models/demo_vm.py](../app/src/mvvm/view_models/demo_vm.py) | 演示 ViewModel：一个可双向绑定的字符串属性 + 一个派生属性 + 一个命令。 | 随对应职责变更维护 |
| [app/src/mvvm/view_models/settings_vm.py](../app/src/mvvm/view_models/settings_vm.py) | 设置页 ViewModel：服务商 / 模型 / 密钥 / 默认模型与思考等级。 | 随对应职责变更维护 |
| [app/src/mvvm/views/chat_pane.py](../app/src/mvvm/views/chat_pane.py) | 聊天面板（可嵌进主窗口的 QWidget）：历史、待办胶囊、流式正文、输入框、发送/停止、状态与错误。 | 随对应职责变更维护 |
| [app/src/mvvm/views/chat_window.py](../app/src/mvvm/views/chat_window.py) | 单窗口聊天壳（ChatPane 的 QMainWindow 外壳）。 | 随对应职责变更维护 |
| [app/src/mvvm/views/demo_window.py](../app/src/mvvm/views/demo_window.py) | 演示页 View：验证属性绑定与命令绑定。 | 随对应职责变更维护 |
| [app/src/mvvm/views/deva_main_window.py](../app/src/mvvm/views/deva_main_window.py) | 主窗口：左侧会话列表 + 右侧对话 / 设置，底部状态栏。 | 随对应职责变更维护 |
| [app/src/mvvm/views/session_list.py](../app/src/mvvm/views/session_list.py) | 左侧会话列表：新建 / 切换 / 重命名 / 归档 / 删除。 | 随对应职责变更维护 |
| [app/src/mvvm/views/settings_pane.py](../app/src/mvvm/views/settings_pane.py) | 设置页（模型与服务商）：列表态 / 服务商详情态 / 模型详情态。 | 随对应职责变更维护 |
| [app/src/mvvm/views/transcript_render.py](../app/src/mvvm/views/transcript_render.py) | 展示条目 → Qt 富文本（工具卡片、图片、待办胶囊的文案都在这里）。 | 随对应职责变更维护 |
| [app/src/mvvm/webui/__init__.py](../app/src/mvvm/webui/__init__.py) | 代码模块 __init__ | 随对应职责变更维护 |
| [app/src/mvvm/webui/assembly.py](../app/src/mvvm/webui/assembly.py) | 回合层对象图装配：把回合宿主、模型网关与工具运行时接成一张图。 | 随对应职责变更维护 |
| [app/src/mvvm/webui/bridge.py](../app/src/mvvm/webui/bridge.py) | 宿主侧的展示层转换：存储消息 → QML 壳正文/工具卡需要的形状。 | 随对应职责变更维护 |
| [app/src/mvvm/webui/host.py](../app/src/mvvm/webui/host.py) | 宿主控制器：把渲染层的 `window.deva.chat.*` 接到真实回合引擎与落盘服务。 | 随对应职责变更维护 |
| [app/src/native_i18n.py](../app/src/native_i18n.py) | Shared catalogue; unknown keys follow Deva's literal-key fallback. | 随对应职责变更维护 |
| [app/src/qml/AgentCards.qml](../app/src/qml/AgentCards.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/Avatar.qml](../app/src/qml/Avatar.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/AvatarStack.qml](../app/src/qml/AvatarStack.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/BotDetail.qml](../app/src/qml/BotDetail.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/ComposerCapsules.qml](../app/src/qml/ComposerCapsules.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/ContextRing.qml](../app/src/qml/ContextRing.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/DecisionProviders.qml](../app/src/qml/DecisionProviders.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/EditContextMenu.qml](../app/src/qml/EditContextMenu.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/ExtensionDetail.qml](../app/src/qml/ExtensionDetail.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/GitMenu.qml](../app/src/qml/GitMenu.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/GitPanel.qml](../app/src/qml/GitPanel.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/I18n.qml](../app/src/qml/I18n.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/Icon.qml](../app/src/qml/Icon.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/IconData.qml](../app/src/qml/IconData.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/InteractionPrompt.qml](../app/src/qml/InteractionPrompt.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/Main.qml](../app/src/qml/Main.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/ModelPicker.qml](../app/src/qml/ModelPicker.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/PersonaRoster.qml](../app/src/qml/PersonaRoster.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/PhonePane.qml](../app/src/qml/PhonePane.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/PlanCards.qml](../app/src/qml/PlanCards.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/PluginSettingsPane.qml](../app/src/qml/PluginSettingsPane.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/ProfilePanel.qml](../app/src/qml/ProfilePanel.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/RemoteBots.qml](../app/src/qml/RemoteBots.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/RewindPanel.qml](../app/src/qml/RewindPanel.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/ScheduledTasks.qml](../app/src/qml/ScheduledTasks.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/SessionFilter.qml](../app/src/qml/SessionFilter.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/SettingsButton.qml](../app/src/qml/SettingsButton.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/SettingsCheck.qml](../app/src/qml/SettingsCheck.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/SettingsField.qml](../app/src/qml/SettingsField.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/SettingsModal.qml](../app/src/qml/SettingsModal.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/SettingsScrollBar.qml](../app/src/qml/SettingsScrollBar.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/SlashMenu.qml](../app/src/qml/SlashMenu.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/SoftShadow.qml](../app/src/qml/SoftShadow.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/TerminalPanel.qml](../app/src/qml/TerminalPanel.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/Theme.qml](../app/src/qml/Theme.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/ThreadRow.qml](../app/src/qml/ThreadRow.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/TurnListPopup.qml](../app/src/qml/TurnListPopup.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/assets/deva-icon.svg](../app/src/qml/assets/deva-icon.svg) | 产品运行资源，随发行包复制并验证 | 随对应职责变更维护 |
| [app/src/qml/avatars/general-pop.svg](../app/src/qml/avatars/general-pop.svg) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/avatars/general.svg](../app/src/qml/avatars/general.svg) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/avatars/user-pop.svg](../app/src/qml/avatars/user-pop.svg) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/avatars/user.svg](../app/src/qml/avatars/user.svg) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/avatars/xiaomajiang-pop.svg](../app/src/qml/avatars/xiaomajiang-pop.svg) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/avatars/xiaomajiang.svg](../app/src/qml/avatars/xiaomajiang.svg) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml/qmldir](../app/src/qml/qmldir) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/qml_shell.py](../app/src/qml_shell.py) | QML 壳的 Python 侧：真实会话 → 列表/正文、输入区发送、offscreen 启动与截图。 | 随对应职责变更维护 |
| [app/src/qml_shell_sessions.py](../app/src/qml_shell_sessions.py) | QML 壳的数据投影：真实会话 → 列表行、落盘消息 → 正文 Markdown、回合增量状态机。 | 随对应职责变更维护 |
| [app/src/utils/app_home.py](../app/src/utils/app_home.py) | 数据根目录的单一判定：`AI_UPPER_HOME` 优先，缺省 `~/.ai_upper`。 | 随对应职责变更维护 |
| [app/src/utils/emoji_font.py](../app/src/utils/emoji_font.py) | Register the bundled emoji fallback without changing the UI text font. | 随对应职责变更维护 |
| [app/src/vendor/README.md](../app/src/vendor/README.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/vendor/qrcodegen.py](../app/src/vendor/qrcodegen.py) | 代码模块 qrcodegen | 随对应职责变更维护 |
| [app/src/web_pair/LICENSE.deva](../app/src/web_pair/LICENSE.deva) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/web_pair/LICENSE.noble](../app/src/web_pair/LICENSE.noble) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/web_pair/client.js](../app/src/web_pair/client.js) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/web_pair/client.ts](../app/src/web_pair/client.ts) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/web_pair/index.html](../app/src/web_pair/index.html) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/web_pair/manifest.webmanifest](../app/src/web_pair/manifest.webmanifest) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/web_pair/remote-crypto.ts](../app/src/web_pair/remote-crypto.ts) | 项目资源或说明文件 | 随对应职责变更维护 |
| [app/src/web_pair/sw.js](../app/src/web_pair/sw.js) | 项目资源或说明文件 | 随对应职责变更维护 |
| [tests/app/fake_qt_ui.py](../tests/app/fake_qt_ui.py) | 假 Qt 控件集：给 `test_deva_panes.py` 等视图测试用。 | 随对应职责变更维护 |
| [tests/app/helpers_png.py](../tests/app/helpers_png.py) | 测试用的最小合法 PNG（1×1 红色）与其它图片夹具。 | 随对应职责变更维护 |
| [tests/app/scripted_transport.py](../tests/app/scripted_transport.py) | 离线假传输：把适配器要吃的 SSE 字节精确喂进去，不需要真起 TLS 服务。 | 随对应职责变更维护 |
| [tests/app/test_agent_task_cards.py](../tests/app/test_agent_task_cards.py) | F81：propose_agent/create_task 名片决定、角色与任务真实落盘。 | 随对应职责变更维护 |
| [tests/app/test_anthropic_provider.py](../tests/app/test_anthropic_provider.py) | Anthropic 适配器的离线测试：SSE 解析、工具调用拼接、错误归一、取消、用量统计。 | 随对应职责变更维护 |
| [tests/integration/test_app_home.py](../tests/integration/test_app_home.py) | 数据根目录与旧名兼容：改名不能丢用户配置，也不能让旧配置静默失效。 | 随对应职责变更维护 |
| [tests/app/test_background_tasks.py](../tests/app/test_background_tasks.py) | F41：成员/后台任务列表、打开、取消的真实状态。 | 随对应职责变更维护 |
| [tests/integration/test_boot_i18n.py](../tests/integration/test_boot_i18n.py) | Bootstrap remains usable before the app and its catalogue can be imported. | 随对应职责变更维护 |
| [tests/app/test_bot_roundtrip.py](../tests/app/test_bot_roundtrip.py) | F63：本地 Telegram API 完整入站→主会话→出站往返（非公网）。 | 随对应职责变更维护 |
| [tests/app/test_cache_pin.py](../tests/app/test_cache_pin.py) | F88：pin 会话在缓存淘汰中不被移除。 | 随对应职责变更维护 |
| [tests/app/test_chat_session_store.py](../tests/app/test_chat_session_store.py) | 会话持久化：Deva 文件格式的读写、索引自愈、重启读回。 | 随对应职责变更维护 |
| [tests/app/test_chat_sessions_vm.py](../tests/app/test_chat_sessions_vm.py) | 会话 ViewModel：左侧列表的增删改查，与聊天 ViewModel 的切换协作。 | 随对应职责变更维护 |
| [tests/app/test_chat_streaming.py](../tests/app/test_chat_streaming.py) | 流式刷新与「停止」：回合跑在后台线程，增量经事件队列回到 UI 线程。 | 随对应职责变更维护 |
| [tests/app/test_chat_vm.py](../tests/app/test_chat_vm.py) | 纵向切片：发送一条消息 → 假 provider 回复 → 工具调用被允许/被拒 → 持久化 → 重启读回。 | 随对应职责变更维护 |
| [tests/app/test_chat_vm_compaction.py](../tests/app/test_chat_vm_compaction.py) | 把压缩接进对话回合：轮首自动压、轮中自动压、手动 `/compact`、界面事件。 | 随对应职责变更维护 |
| [tests/app/test_chat_vm_todos.py](../tests/app/test_chat_vm_todos.py) | `todo_write` 接进对话回合：边车落盘、界面状态、跨轮提醒、用户取消。 | 随对应职责变更维护 |
| [tests/tools/test_ci_tail.py](../tests/tools/test_ci_tail.py) | Tests for tools/ci_tail.py, the CI failure-text publisher. | 随对应职责变更维护 |
| [tests/app/test_compaction.py](../tests/app/test_compaction.py) | 上下文压缩的离线测试（Deva `compaction.ts` 的移植）。 | 随对应职责变更维护 |
| [tests/app/test_context_window.py](../tests/app/test_context_window.py) | 上下文窗口 / 输出上限的纯函数测试（对齐 Deva shared/context.ts）。 | 随对应职责变更维护 |
| [tests/app/test_deliverables.py](../tests/app/test_deliverables.py) | 交付卡（`present_files`）：边车写入 + 四个操作 + 路径白名单。 | 随对应职责变更维护 |
| [tests/app/test_deva_panes.py](../tests/app/test_deva_panes.py) | 三个面板的行为：会话列表、设置页，以及把它们装起来的主窗口。 | 随对应职责变更维护 |
| [tests/app/test_display_cache.py](../tests/app/test_display_cache.py) | Display reuse, invalidation and bounded ownership in a real QML window. | 随对应职责变更维护 |
| [tests/app/test_emoji_font.py](../tests/app/test_emoji_font.py) | Bundled emoji fallback must provide glyphs, not the font's .notdef box. | 随对应职责变更维护 |
| [tests/app/test_extension_runtime.py](../tests/app/test_extension_runtime.py) | 代码模块 test_extension_runtime | 随对应职责变更维护 |
| [tests/app/test_extension_settings.py](../tests/app/test_extension_settings.py) | 代码模块 test_extension_settings | 随对应职责变更维护 |
| [tests/app/test_feishu_inbound.py](../tests/app/test_feishu_inbound.py) | 飞书入站：protobuf 帧编解码与缺凭据真实拒绝。 | 随对应职责变更维护 |
| [tests/app/test_git_full.py](../tests/app/test_git_full.py) | F85：Git 面板完整常用操作的真实临时仓库验证。 | 随对应职责变更维护 |
| [tests/app/test_git_panel.py](../tests/app/test_git_panel.py) | F85 Git 面板最小子集：真实 git 状态的 stage/commit/branch/log。 | 随对应职责变更维护 |
| [tests/integration/test_history_pagination.py](../tests/integration/test_history_pagination.py) | F86：最后 10 轮初始、更早 10 轮加载、过期 revision 丢弃。 | 随对应职责变更维护 |
| [tests/app/test_host_write.py](../tests/app/test_host_write.py) | 宿主 `ChatHost` 的写路径：会话生命周期、事件形状、压缩、待办、受信根。 | 随对应职责变更维护 |
| [tests/app/test_humation_runtime.py](../tests/app/test_humation_runtime.py) | 代码模块 test_humation_runtime | 随对应职责变更维护 |
| [tests/app/test_legacy_i18n.py](../tests/app/test_legacy_i18n.py) | 代码模块 test_legacy_i18n | 随对应职责变更维护 |
| [tests/app/test_markdown_body.py](../tests/app/test_markdown_body.py) | ``markdown.body``：可复用的正文文档对象（渲染 + 高亮 + 主题 + 宽度）。 | 随对应职责变更维护 |
| [tests/app/test_markdown_chunked.py](../tests/app/test_markdown_chunked.py) | 分块渲染（``document._render_chunked``）的保真与边界回归。 | 随对应职责变更维护 |
| [tests/app/test_markdown_document.py](../tests/app/test_markdown_document.py) | ``markdown.document``：把解析树写进 ``QTextDocument`` 的渲染器。 | 随对应职责变更维护 |
| [tests/app/test_markdown_highlight.py](../tests/app/test_markdown_highlight.py) | ``markdown.highlight``：按块属性里的语言标签做词法着色。 | 随对应职责变更维护 |
| [tests/app/test_markdown_parser.py](../tests/app/test_markdown_parser.py) | ``markdown.parser``：纯 Python 的块级/行内解析（不 import Qt）。 | 随对应职责变更维护 |
| [tests/app/test_model_view_and_todos.py](../tests/app/test_model_view_and_todos.py) | 模型视图（model-view.ts）、复读检测（repetition.ts）、待办清单（todos.ts）的离线测试。 | 随对应职责变更维护 |
| [tests/app/test_native_i18n.py](../tests/app/test_native_i18n.py) | Catalogue parity and real QML live-language/persistence regression tests. | 随对应职责变更维护 |
| [tests/app/test_openai_provider.py](../tests/app/test_openai_provider.py) | OpenAI Chat Completions 适配器离线测试。 | 随对应职责变更维护 |
| [tests/app/test_phone_cards.py](../tests/app/test_phone_cards.py) | 代码模块 test_phone_cards | 随对应职责变更维护 |
| [tests/app/test_phone_files.py](../tests/app/test_phone_files.py) | 代码模块 test_phone_files | 随对应职责变更维护 |
| [tests/app/test_phone_install.py](../tests/app/test_phone_install.py) | 代码模块 test_phone_install | 随对应职责变更维护 |
| [tests/app/test_phone_sessions.py](../tests/app/test_phone_sessions.py) | Phone authorization must use the same scope as its session list. | 随对应职责变更维护 |
| [tests/app/test_phone_tasks.py](../tests/app/test_phone_tasks.py) | 代码模块 test_phone_tasks | 随对应职责变更维护 |
| [tests/app/test_phone_uploads.py](../tests/app/test_phone_uploads.py) | 代码模块 test_phone_uploads | 随对应职责变更维护 |
| [tests/integration/test_plan_flow.py](../tests/integration/test_plan_flow.py) | F32：exit_plan 工具真实阻塞、卡片点击决定、plans 边车写盘。 | 随对应职责变更维护 |
| [tests/integration/test_plugin_host_requirements.py](../tests/integration/test_plugin_host_requirements.py) | Explicitly unverified Studio contracts; these skips are not implementation evidence. | 随对应职责变更维护 |
| [tests/app/test_plugin_port.py](../tests/app/test_plugin_port.py) | 代码模块 test_plugin_port | 随对应职责变更维护 |
| [tests/app/test_plugin_recovery.py](../tests/app/test_plugin_recovery.py) | 代码模块 test_plugin_recovery | 随对应职责变更维护 |
| [tests/app/test_plugin_runtime.py](../tests/app/test_plugin_runtime.py) | 代码模块 test_plugin_runtime | 随对应职责变更维护 |
| [tests/app/test_prepare_thread_affinity.py](../tests/app/test_prepare_thread_affinity.py) | Rich-text worker results must remain safe to lay out and dispose on the GUI thread. | 随对应职责变更维护 |
| [tests/app/test_provider_adapters.py](../tests/app/test_provider_adapters.py) | SSE 分帧、思考等级映射、模型引用解析、服务商注册表的离线测试。 | 随对应职责变更维护 |
| [tests/app/test_provider_headers.py](../tests/app/test_provider_headers.py) | 自定义请求头（Deva `shared/provider-headers.ts`）与 403 文案的离线测试。 | 随对应职责变更维护 |
| [tests/app/test_provider_models_fetch.py](../tests/app/test_provider_models_fetch.py) | F67：从服务商拉取模型列表（provider:list-models）。 | 随对应职责变更维护 |
| [tests/app/test_provider_setup.py](../tests/app/test_provider_setup.py) | 真实 provider 装配的离线测试：配置 → 解析 → 密钥 → 适配器，全程不发网络。 | 随对应职责变更维护 |
| [tests/app/test_provider_tools.py](../tests/app/test_provider_tools.py) | Provider 归一化、假 provider 剧本、路径守卫与 read_file 工具。 | 随对应职责变更维护 |
| [tests/tools/test_py38_compat.py](../tests/tools/test_py38_compat.py) | 守卫：应用与构建工具必须能在 Python 3.8 上 import 成功。 | 随对应职责变更维护 |
| [tests/app/test_qml_activity_cards.py](../tests/app/test_qml_activity_cards.py) | F30：工具调用/工具结果/思考/子代理活动在 QML 正文真实渲染。 | 随对应职责变更维护 |
| [tests/app/test_qml_attachments_drop.py](../tests/app/test_qml_attachments_drop.py) | 拖放与粘贴附件：原版 `fs:dropped-entries` / `fs:paste-attachment` 的 QML 对位。 | 随对应职责变更维护 |
| [tests/app/test_qml_broken_image.py](../tests/app/test_qml_broken_image.py) | The native broken-image resource must actually render in QML, before bare alt. | 随对应职责变更维护 |
| [tests/app/test_qml_capsules.py](../tests/app/test_qml_capsules.py) | F38/F40：输入框上方 Todo 胶囊与待插入队列。 | 随对应职责变更维护 |
| [tests/app/test_qml_chat_files.py](../tests/app/test_qml_chat_files.py) | QML 入口的附件贴片 / 交付卡：数据投影、通道接线、路径白名单。 | 随对应职责变更维护 |
| [tests/app/test_qml_chat_files_ui.py](../tests/app/test_qml_chat_files_ui.py) | QML 入口的附件贴片 / 交付卡：数据层判据 + 壳槽位的路径安全 + 回形针真实选文件。 | 随对应职责变更维护 |
| [tests/integration/test_qml_clipboard_files.py](../tests/integration/test_qml_clipboard_files.py) | F47：剪贴板文件 URL 粘贴为附件（真实 QClipboard + QTest Ctrl+V）。 | 随对应职责变更维护 |
| [tests/app/test_qml_code_scroll.py](../tests/app/test_qml_code_scroll.py) | Real horizontal/vertical wheel events on independent overflowing code blocks. | 随对应职责变更维护 |
| [tests/app/test_qml_context_menu.py](../tests/app/test_qml_context_menu.py) | 会话右键菜单与删除确认框：真实 QML 窗口 + ``QTest.mouseClick``。 | 随对应职责变更维护 |
| [tests/app/test_qml_context_ring.py](../tests/app/test_qml_context_ring.py) | 上下文圆环与容量卡片：真实点击 + QML 属性断言。 | 随对应职责变更维护 |
| [tests/app/test_qml_edit_menu.py](../tests/app/test_qml_edit_menu.py) | 编辑区右键菜单：deva 主进程 index.ts:183-217 的原生 edit 菜单（剪切/复制/粘贴/全选）。 | 随对应职责变更维护 |
| [tests/app/test_qml_extension_details.py](../tests/app/test_qml_extension_details.py) | Real mouse drill-down must not leave a modal/window alive after closing. | 随对应职责变更维护 |
| [tests/app/test_qml_external_settings.py](../tests/app/test_qml_external_settings.py) | A stale QML selection must not overwrite Desktop/Studio config or session state. | 随对应职责变更维护 |
| [tests/integration/test_qml_git_panel.py](../tests/integration/test_qml_git_panel.py) | F85：Git 面板真实键鼠保存身份、触发 AI 信息（无模型时 unverified）。 | 随对应职责变更维护 |
| [tests/app/test_qml_icon_dpi.py](../tests/app/test_qml_icon_dpi.py) | Exercise offscreen rasterization in a fresh Qt process at each screen DPR. | 随对应职责变更维护 |
| [tests/integration/test_qml_ime_code.py](../tests/integration/test_qml_ime_code.py) | F84 code path: synthetic preedit/commit events on the real QML composer. | 随对应职责变更维护 |
| [tests/app/test_qml_insert.py](../tests/app/test_qml_insert.py) | F38：回合中插话进入模型边界队列，撤回取回原文。 | 随对应职责变更维护 |
| [tests/app/test_qml_links.py](../tests/app/test_qml_links.py) | 正文链接点击：原版 `<a>` 由 Chromium 打开，QML 侧必须显式接 linkActivated。 | 随对应职责变更维护 |
| [tests/app/test_qml_model_picker.py](../tests/app/test_qml_model_picker.py) | 输入区两个贴片的下拉：模型列表 / 思考等级（真实 ``QTest.mouseClick``）。 | 随对应职责变更维护 |
| [tests/tools/test_qml_packaging.py](../tests/tools/test_qml_packaging.py) | QML 必须跟着打包产物走，且不能只留在源码树里。 | 随对应职责变更维护 |
| [tests/app/test_qml_persona_management.py](../tests/app/test_qml_persona_management.py) | F52-F56：角色花名册资料卡、编辑、删除、头像、排序。 | 随对应职责变更维护 |
| [tests/app/test_qml_plugin_settings.py](../tests/app/test_qml_plugin_settings.py) | 代码模块 test_qml_plugin_settings | 随对应职责变更维护 |
| [tests/integration/test_qml_profile.py](../tests/integration/test_qml_profile.py) | F76：本机用户头像真实选择/清除并读写盘。 | 随对应职责变更维护 |
| [tests/integration/test_qml_quote_delete.py](../tests/integration/test_qml_quote_delete.py) | F34/F35/F36：正文右键引用选中，以及删除最后一轮真实写盘。 | 随对应职责变更维护 |
| [tests/app/test_qml_scrollbars.py](../tests/app/test_qml_scrollbars.py) | 会话侧栏 / 正文区滚动条：真实 QML ScrollBar 的几何、配色与滚动行为。 | 随对应职责变更维护 |
| [tests/app/test_qml_session_switch.py](../tests/app/test_qml_session_switch.py) | Ordinary sidebar switching keeps body semantics without replacing unchanged lists. | 随对应职责变更维护 |
| [tests/app/test_qml_settings_models.py](../tests/app/test_qml_settings_models.py) | 设置 › 模型 / 关于两页的数据投影（`mvvm.services.settings_models`）离线测试。 | 随对应职责变更维护 |
| [tests/app/test_qml_settings_overlay.py](../tests/app/test_qml_settings_overlay.py) | 设置浮层：背景保持可见 + 左导航图标与只读原版逐项一致。 | 随对应职责变更维护 |
| [tests/app/test_qml_settings_provider.py](../tests/app/test_qml_settings_provider.py) | 设置 › Models：服务商详情顶栏「删除」与其确认卡片的交互测试。 | 随对应职责变更维护 |
| [tests/app/test_qml_settings_theme.py](../tests/app/test_qml_settings_theme.py) | Settings controls must switch on the existing window, including system changes. | 随对应职责变更维护 |
| [tests/app/test_qml_shell.py](../tests/app/test_qml_shell.py) | QML 壳的数据投影与发送链路。 | 随对应职责变更维护 |
| [tests/integration/test_qml_side_peek.py](../tests/integration/test_qml_side_peek.py) | F11：Esc 收回收起状态下的会话浮出列表。 | 随对应职责变更维护 |
| [tests/app/test_qml_sidebar.py](../tests/app/test_qml_sidebar.py) | 侧栏会话行：按 deva CSS/DOM 取宽高、内边距、圆角与 hover/selected/active 三态底色。 | 随对应职责变更维护 |
| [tests/app/test_qml_sidebar_collapse.py](../tests/app/test_qml_sidebar_collapse.py) | 会话列表收起：原版 Ctrl/Cmd+B 切换 + 收起后悬停「对话」图标 200ms 浮出（peek）。 | 随对应职责变更维护 |
| [tests/integration/test_qml_sidebar_resize.py](../tests/integration/test_qml_sidebar_resize.py) | F27：会话侧栏宽度真实拖动并落盘。 | 随对应职责变更维护 |
| [tests/integration/test_qml_skill_import.py](../tests/integration/test_qml_skill_import.py) | F70：扩展页真实点击导入 .md 技能并刷新列表。 | 随对应职责变更维护 |
| [tests/app/test_qml_slash_menu.py](../tests/app/test_qml_slash_menu.py) | 输入框 `/` 指令联想：真实键盘输入 `/` 打开，Enter 执行 compact。 | 随对应职责变更维护 |
| [tests/app/test_qml_stop_generation.py](../tests/app/test_qml_stop_generation.py) | 停止生成：原版 Composer 的停止键（busy 时同位置切成 Square 中性键）。 | 随对应职责变更维护 |
| [tests/app/test_qml_table_grid.py](../tests/app/test_qml_table_grid.py) | 表格网格 overlay：QQuickTextEdit 不画单元格边框，且表格级 1px 会落在半像素上。 | 随对应职责变更维护 |
| [tests/integration/test_qml_terminal.py](../tests/integration/test_qml_terminal.py) | F79：真实 bash QProcess 终端，输入命令并读回 stdout。 | 随对应职责变更维护 |
| [tests/app/test_qml_tray.py](../tests/app/test_qml_tray.py) | 托盘/通知：无托盘平台必须打印真实不可用原因，不伪造成功（deva index.ts:235-272）。 | 随对应职责变更维护 |
| [tests/app/test_qml_unread.py](../tests/app/test_qml_unread.py) | 未读红点：回合在非当前会话结束时标未读，打开该会话即清除。 | 随对应职责变更维护 |
| [tests/app/test_qml_window_controls.py](../tests/app/test_qml_window_controls.py) | 标题栏窗口控件：真实 QML 窗口 + 像素几何 + ``QTest.mouseClick`` 状态断言。 | 随对应职责变更维护 |
| [tests/app/test_qml_workspace_mount.py](../tests/app/test_qml_workspace_mount.py) | Workspace picker events, persistence, trust boundary and icon clipping regression. | 随对应职责变更维护 |
| [tests/app/test_remote_bots_local.py](../tests/app/test_remote_bots_local.py) | F62-F63：机器人本地端点协议往返（真实 HTTP 请求/响应）。 | 随对应职责变更维护 |
| [tests/app/test_responses_provider.py](../tests/app/test_responses_provider.py) | OpenAI Responses API 适配器离线测试。 | 随对应职责变更维护 |
| [tests/app/test_role_memory.py](../tests/app/test_role_memory.py) | F56：角色记忆 v2 真实写盘/读回。 | 随对应职责变更维护 |
| [tests/integration/test_save_retry.py](../tests/integration/test_save_retry.py) | F87：真实写失败（路径变目录）后的可见错误与重试落盘。 | 随对应职责变更维护 |
| [tests/app/test_secrets_vault.py](../tests/app/test_secrets_vault.py) | 密钥存储：文件后端往返、篡改检测、keyring 不可用时的降级、权限与「明文不落盘」。 | 随对应职责变更维护 |
| [tests/app/test_settings_external_edit.py](../tests/app/test_settings_external_edit.py) | The desktop model mirror must not lose edits made by another process. | 随对应职责变更维护 |
| [tests/app/test_settings_service.py](../tests/app/test_settings_service.py) | 应用配置 `config.json`：顶层浅合并、None 删除、坏文件回落空、写失败必须抛出。 | 随对应职责变更维护 |
| [tests/app/test_settings_vm.py](../tests/app/test_settings_vm.py) | 设置页 ViewModel：服务商 / 模型 / 密钥 / 默认模型的读写语义。 | 随对应职责变更维护 |
| [tests/app/test_settings_write.py](../tests/app/test_settings_write.py) | 角色与技能的写路径：落盘语义、边界与「失败恒回 ok」口径。 | 随对应职责变更维护 |
| [tests/app/test_single_instance.py](../tests/app/test_single_instance.py) | 单实例锁：第二个进程只唤起既有窗口后退出（deva main/index.ts:276-286）。 | 随对应职责变更维护 |
| [tests/app/test_skill_import.py](../tests/app/test_skill_import.py) | F70：技能 .md/.zip 导入，校验目录、启用位与 zip-slip。 | 随对应职责变更维护 |
| [tests/app/test_skill_store.py](../tests/app/test_skill_store.py) | 技能服务：目录扫描、frontmatter 解析、内置元技能、启用/角色配置语义。 | 随对应职责变更维护 |
| [tests/app/test_subagents.py](../tests/app/test_subagents.py) | F80：五种内置子智能体类型、工具白名单与子会话派发。 | 随对应职责变更维护 |
| [tests/app/test_tool_policy.py](../tests/app/test_tool_policy.py) | 工具权限判定（allow / deny）：分类、交互轮放行、挂载判据、密封轮拒绝、执行期守卫。 | 随对应职责变更维护 |
| [tests/app/test_tools_full.py](../tests/app/test_tools_full.py) | 工具全集：`read_file`（文本 / 图片 / Office）、`list_dir`、`glob`、`grep`、`write_file`、 | 随对应职责变更维护 |
| [tests/app/test_transcript_render.py](../tests/app/test_transcript_render.py) | 对话正文渲染：工具卡片、内联图片占位、待办胶囊文案（纯函数，不碰 Qt）。 | 随对应职责变更维护 |
| [tests/app/test_update_download.py](../tests/app/test_update_download.py) | F75：更新包下载到临时文件，installUpdate 只对真实存在的文件打开。 | 随对应职责变更维护 |
| [tests/app/test_update_install_gio.py](../tests/app/test_update_install_gio.py) | F75：无 xdg-open 时用 GIO 默认应用真实打开安装包。 | 随对应职责变更维护 |
| [tests/app/test_web_pairing.py](../tests/app/test_web_pairing.py) | F62-F63：Web 安全配对本地入口（真实 HTTP 页面与一次性票据）。 | 随对应职责变更维护 |
| [audit-tools/gen_migration_plan.py](../audit-tools/gen_migration_plan.py) | 生成 docs/MIGRATION-PLAN.md：以 Deva 主进程实际注册的 158 个 IPC 通道为契约主轴。 | 随对应职责变更维护 |
| [audit-tools/scan_deva_ipc.py](../audit-tools/scan_deva_ipc.py) | Scan Deva main-process IPC registrations (read-only) into /tmp/deva_ipc.json. | 随对应职责变更维护 |
| [audit-tools/screenshot_app.py](../audit-tools/screenshot_app.py) | Audit helper: build the real MVVM window graph, screenshot main + about. | 随对应职责变更维护 |
| [audit-tools/verify_demo_page.py](../audit-tools/verify_demo_page.py) | Verify the demo page end to end against real PySide6. | 随对应职责变更维护 |
| [audit-tools/xvfb_run.py](../audit-tools/xvfb_run.py) | Audit helper: real X11 window under Xvfb, grab both windows, quit the loop. | 随对应职责变更维护 |
| [docs/BUILD-PROGRESS.md](../docs/BUILD-PROGRESS.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/MIGRATION-PLAN.md](../docs/MIGRATION-PLAN.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/PLUGIN-PORT.md](../docs/PLUGIN-PORT.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/ROADMAP-NEXT.md](../docs/ROADMAP-NEXT.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/STAGE5-CLOSEOUT-REPORT.md](../docs/STAGE5-CLOSEOUT-REPORT.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/STAGE6-CLOSEOUT-REPORT.md](../docs/STAGE6-CLOSEOUT-REPORT.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/FINAL-CLOSEOUT.md](../docs/audit/FINAL-CLOSEOUT.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/IPC-158-LEDGER.md](../docs/audit/IPC-158-LEDGER.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/bot-detail/compare-identical-dark.png](../docs/audit/bot-detail/compare-identical-dark.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/bot-detail/compare-identical-light.png](../docs/audit/bot-detail/compare-identical-light.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/bot-detail/compare-identical.json](../docs/audit/bot-detail/compare-identical.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/bot-detail/dark-secret-real-os-saved-geometry.json](../docs/audit/bot-detail/dark-secret-real-os-saved-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/bot-detail/detail-dark.png](../docs/audit/bot-detail/detail-dark.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/bot-detail/detail-light.png](../docs/audit/bot-detail/detail-light.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/bot-detail/detail.md](../docs/audit/bot-detail/detail.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/bot-detail/deva-fields-dark.json](../docs/audit/bot-detail/deva-fields-dark.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/bot-detail/deva-fields-light.json](../docs/audit/bot-detail/deva-fields-light.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/bot-detail/environment.md](../docs/audit/bot-detail/environment.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/bot-detail/full.log](../docs/audit/bot-detail/full.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/bot-detail/identical-fixture.json](../docs/audit/bot-detail/identical-fixture.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/bot-detail/ime-abi.log](../docs/audit/bot-detail/ime-abi.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/bot-detail/light-secret-real-os-saved-geometry.json](../docs/audit/bot-detail/light-secret-real-os-saved-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/bot-detail/pixel-attempt.log](../docs/audit/bot-detail/pixel-attempt.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/bot-detail/pixel-compare.log](../docs/audit/bot-detail/pixel-compare.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/bot-detail/readback.json](../docs/audit/bot-detail/readback.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/bot-detail/remaining.md](../docs/audit/bot-detail/remaining.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/bot-detail/repeats.log](../docs/audit/bot-detail/repeats.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/bot-detail/ui.log](../docs/audit/bot-detail/ui.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/contracts-browser-terminal-deliverables-remote-update.md](../docs/audit/contracts-browser-terminal-deliverables-remote-update.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/contracts-chat.md](../docs/audit/contracts-chat.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/contracts-fs-secrets-personas-skills-config-profile-provider-window-clipboard.md](../docs/audit/contracts-fs-secrets-personas-skills-config-profile-provider-window-clipboard.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/contracts-git-tasks-memory-mcp.md](../docs/audit/contracts-git-tasks-memory-mcp.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/chooser-dark.log](../docs/audit/deep-boundary/chooser-dark.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/chooser-dark.png](../docs/audit/deep-boundary/chooser-dark.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/chooser-light.log](../docs/audit/deep-boundary/chooser-light.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/chooser-light.png](../docs/audit/deep-boundary/chooser-light.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/chooser.log](../docs/audit/deep-boundary/chooser.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/chooser.md](../docs/audit/deep-boundary/chooser.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/composition.log](../docs/audit/deep-boundary/composition.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/core-gdb.log](../docs/audit/deep-boundary/core-gdb.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/core-instructions.log](../docs/audit/deep-boundary/core-instructions.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/core-matching-electron.log](../docs/audit/deep-boundary/core-matching-electron.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/core-trap-string.log](../docs/audit/deep-boundary/core-trap-string.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/electron-core.md](../docs/audit/deep-boundary/electron-core.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/fcitx-daemon.log](../docs/audit/deep-boundary/fcitx-daemon.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/fcitx-dark.log](../docs/audit/deep-boundary/fcitx-dark.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/fcitx-light.log](../docs/audit/deep-boundary/fcitx-light.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/final.md](../docs/audit/deep-boundary/final.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/full-confirm.exit](../docs/audit/deep-boundary/full-confirm.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/full-confirm.log](../docs/audit/deep-boundary/full-confirm.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/full.log](../docs/audit/deep-boundary/full.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/gdb-download.log](../docs/audit/deep-boundary/gdb-download.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/gdb-extra.log](../docs/audit/deep-boundary/gdb-extra.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/graceful-electron.log](../docs/audit/deep-boundary/graceful-electron.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/graceful-shutdown.json](../docs/audit/deep-boundary/graceful-shutdown.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/graceful-shutdown.log](../docs/audit/deep-boundary/graceful-shutdown.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/graceful-xvfb.log](../docs/audit/deep-boundary/graceful-xvfb.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/ime-async.log](../docs/audit/deep-boundary/ime-async.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/ime-dark-commit.png](../docs/audit/deep-boundary/ime-dark-commit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/ime-dark-dbus.log](../docs/audit/deep-boundary/ime-dark-dbus.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/ime-dark-preedit.png](../docs/audit/deep-boundary/ime-dark-preedit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/ime-dark-readback.json](../docs/audit/deep-boundary/ime-dark-readback.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/ime-dark.log](../docs/audit/deep-boundary/ime-dark.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/ime-light-commit.png](../docs/audit/deep-boundary/ime-light-commit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/ime-light-dbus.log](../docs/audit/deep-boundary/ime-light-dbus.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/ime-light-preedit.png](../docs/audit/deep-boundary/ime-light-preedit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/ime-light-readback.json](../docs/audit/deep-boundary/ime-light-readback.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/ime-light.log](../docs/audit/deep-boundary/ime-light.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/ime-preedit.png](../docs/audit/deep-boundary/ime-preedit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/ime.log](../docs/audit/deep-boundary/ime.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/ime.md](../docs/audit/deep-boundary/ime.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/ime.png](../docs/audit/deep-boundary/ime.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/manifest.json](../docs/audit/deep-boundary/manifest.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/minimal-electron.log](../docs/audit/deep-boundary/minimal-electron.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/minimal-shutdown.json](../docs/audit/deep-boundary/minimal-shutdown.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/minimal-shutdown.log](../docs/audit/deep-boundary/minimal-shutdown.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/minimal-xvfb.log](../docs/audit/deep-boundary/minimal-xvfb.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel-dark.log](../docs/audit/deep-boundary/pixel-dark.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel-light.log](../docs/audit/deep-boundary/pixel-light.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel-measure.log](../docs/audit/deep-boundary/pixel-measure.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/composition.json](../docs/audit/deep-boundary/pixel/composition.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-all-roles-geometry.json](../docs/audit/deep-boundary/pixel/dark-all-roles-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-all-roles-popup-geometry.json](../docs/audit/deep-boundary/pixel/dark-all-roles-popup-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-all-roles-popup.png](../docs/audit/deep-boundary/pixel/dark-all-roles-popup.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-all-roles.png](../docs/audit/deep-boundary/pixel/dark-all-roles.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-composition.png](../docs/audit/deep-boundary/pixel/dark-composition.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-fixture.json](../docs/audit/deep-boundary/pixel/dark-fixture.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-font-settings.json](../docs/audit/deep-boundary/pixel/dark-font-settings.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-hint-0-phase-0-geometry.json](../docs/audit/deep-boundary/pixel/dark-hint-0-phase-0-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-hint-0-phase-0.5-geometry.json](../docs/audit/deep-boundary/pixel/dark-hint-0-phase-0.5-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-hint-0-phase-0.5.png](../docs/audit/deep-boundary/pixel/dark-hint-0-phase-0.5.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-hint-0-phase-0.png](../docs/audit/deep-boundary/pixel/dark-hint-0-phase-0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-hint-1-phase-0-geometry.json](../docs/audit/deep-boundary/pixel/dark-hint-1-phase-0-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-hint-1-phase-0.5-geometry.json](../docs/audit/deep-boundary/pixel/dark-hint-1-phase-0.5-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-hint-1-phase-0.5.png](../docs/audit/deep-boundary/pixel/dark-hint-1-phase-0.5.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-hint-1-phase-0.png](../docs/audit/deep-boundary/pixel/dark-hint-1-phase-0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-hint-2-phase-0-geometry.json](../docs/audit/deep-boundary/pixel/dark-hint-2-phase-0-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-hint-2-phase-0.5-geometry.json](../docs/audit/deep-boundary/pixel/dark-hint-2-phase-0.5-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-hint-2-phase-0.5.png](../docs/audit/deep-boundary/pixel/dark-hint-2-phase-0.5.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-hint-2-phase-0.png](../docs/audit/deep-boundary/pixel/dark-hint-2-phase-0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-hint-3-phase-0-geometry.json](../docs/audit/deep-boundary/pixel/dark-hint-3-phase-0-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-hint-3-phase-0.5-geometry.json](../docs/audit/deep-boundary/pixel/dark-hint-3-phase-0.5-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-hint-3-phase-0.5.png](../docs/audit/deep-boundary/pixel/dark-hint-3-phase-0.5.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-hint-3-phase-0.png](../docs/audit/deep-boundary/pixel/dark-hint-3-phase-0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-list-geometry.json](../docs/audit/deep-boundary/pixel/dark-list-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-list.png](../docs/audit/deep-boundary/pixel/dark-list.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-mcp-bottom-geometry.json](../docs/audit/deep-boundary/pixel/dark-mcp-bottom-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-mcp-bottom.png](../docs/audit/deep-boundary/pixel/dark-mcp-bottom.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-mcp-detail-geometry.json](../docs/audit/deep-boundary/pixel/dark-mcp-detail-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-mcp-detail.png](../docs/audit/deep-boundary/pixel/dark-mcp-detail.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-menu-keyboard-end-geometry.json](../docs/audit/deep-boundary/pixel/dark-menu-keyboard-end-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-menu-keyboard-end.png](../docs/audit/deep-boundary/pixel/dark-menu-keyboard-end.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-roles-popup-geometry.json](../docs/audit/deep-boundary/pixel/dark-roles-popup-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-roles-popup.png](../docs/audit/deep-boundary/pixel/dark-roles-popup.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-shadow-baseline-geometry.json](../docs/audit/deep-boundary/pixel/dark-shadow-baseline-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-shadow-baseline.png](../docs/audit/deep-boundary/pixel/dark-shadow-baseline.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-shadow-color-css.png](../docs/audit/deep-boundary/pixel/dark-shadow-color-css.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-shadow-color-production.png](../docs/audit/deep-boundary/pixel/dark-shadow-color-production.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-shadow-hidden-geometry.json](../docs/audit/deep-boundary/pixel/dark-shadow-hidden-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-shadow-hidden.png](../docs/audit/deep-boundary/pixel/dark-shadow-hidden.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-shadow-phase-0-radius-0-border-0-geometry.json](../docs/audit/deep-boundary/pixel/dark-shadow-phase-0-radius-0-border-0-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-shadow-phase-0-radius-0-border-0.png](../docs/audit/deep-boundary/pixel/dark-shadow-phase-0-radius-0-border-0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-shadow-phase-0-radius-0-border-1.0-geometry.json](../docs/audit/deep-boundary/pixel/dark-shadow-phase-0-radius-0-border-1.0-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-shadow-phase-0-radius-0-border-1.0.png](../docs/audit/deep-boundary/pixel/dark-shadow-phase-0-radius-0-border-1.0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-shadow-phase-0-radius-12.0-border-0-geometry.json](../docs/audit/deep-boundary/pixel/dark-shadow-phase-0-radius-12.0-border-0-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-shadow-phase-0-radius-12.0-border-0.png](../docs/audit/deep-boundary/pixel/dark-shadow-phase-0-radius-12.0-border-0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-shadow-phase-0-radius-12.0-border-1.0-geometry.json](../docs/audit/deep-boundary/pixel/dark-shadow-phase-0-radius-12.0-border-1.0-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-shadow-phase-0-radius-12.0-border-1.0.png](../docs/audit/deep-boundary/pixel/dark-shadow-phase-0-radius-12.0-border-1.0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-shadow-phase-0.5-radius-0-border-0-geometry.json](../docs/audit/deep-boundary/pixel/dark-shadow-phase-0.5-radius-0-border-0-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-shadow-phase-0.5-radius-0-border-0.png](../docs/audit/deep-boundary/pixel/dark-shadow-phase-0.5-radius-0-border-0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-shadow-phase-0.5-radius-0-border-1.0-geometry.json](../docs/audit/deep-boundary/pixel/dark-shadow-phase-0.5-radius-0-border-1.0-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-shadow-phase-0.5-radius-0-border-1.0.png](../docs/audit/deep-boundary/pixel/dark-shadow-phase-0.5-radius-0-border-1.0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-shadow-phase-0.5-radius-12.0-border-0-geometry.json](../docs/audit/deep-boundary/pixel/dark-shadow-phase-0.5-radius-12.0-border-0-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-shadow-phase-0.5-radius-12.0-border-0.png](../docs/audit/deep-boundary/pixel/dark-shadow-phase-0.5-radius-12.0-border-0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-shadow-phase-0.5-radius-12.0-border-1.0-geometry.json](../docs/audit/deep-boundary/pixel/dark-shadow-phase-0.5-radius-12.0-border-1.0-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-shadow-phase-0.5-radius-12.0-border-1.0.png](../docs/audit/deep-boundary/pixel/dark-shadow-phase-0.5-radius-12.0-border-1.0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-shadow-reference-left.png](../docs/audit/deep-boundary/pixel/dark-shadow-reference-left.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-shadow-settings.json](../docs/audit/deep-boundary/pixel/dark-shadow-settings.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-skill-detail-geometry.json](../docs/audit/deep-boundary/pixel/dark-skill-detail-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-skill-detail.png](../docs/audit/deep-boundary/pixel/dark-skill-detail.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-state-check-geometry.json](../docs/audit/deep-boundary/pixel/dark-state-check-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-state-check.png](../docs/audit/deep-boundary/pixel/dark-state-check.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/dark-text-reference-left.png](../docs/audit/deep-boundary/pixel/dark-text-reference-left.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/hint-measurements.json](../docs/audit/deep-boundary/pixel/hint-measurements.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-all-roles-geometry.json](../docs/audit/deep-boundary/pixel/light-all-roles-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-all-roles-popup-geometry.json](../docs/audit/deep-boundary/pixel/light-all-roles-popup-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-all-roles-popup.png](../docs/audit/deep-boundary/pixel/light-all-roles-popup.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-all-roles.png](../docs/audit/deep-boundary/pixel/light-all-roles.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-composition.png](../docs/audit/deep-boundary/pixel/light-composition.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-fixture.json](../docs/audit/deep-boundary/pixel/light-fixture.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-font-settings.json](../docs/audit/deep-boundary/pixel/light-font-settings.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-hint-0-phase-0-geometry.json](../docs/audit/deep-boundary/pixel/light-hint-0-phase-0-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-hint-0-phase-0.5-geometry.json](../docs/audit/deep-boundary/pixel/light-hint-0-phase-0.5-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-hint-0-phase-0.5.png](../docs/audit/deep-boundary/pixel/light-hint-0-phase-0.5.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-hint-0-phase-0.png](../docs/audit/deep-boundary/pixel/light-hint-0-phase-0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-hint-1-phase-0-geometry.json](../docs/audit/deep-boundary/pixel/light-hint-1-phase-0-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-hint-1-phase-0.5-geometry.json](../docs/audit/deep-boundary/pixel/light-hint-1-phase-0.5-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-hint-1-phase-0.5.png](../docs/audit/deep-boundary/pixel/light-hint-1-phase-0.5.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-hint-1-phase-0.png](../docs/audit/deep-boundary/pixel/light-hint-1-phase-0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-hint-2-phase-0-geometry.json](../docs/audit/deep-boundary/pixel/light-hint-2-phase-0-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-hint-2-phase-0.5-geometry.json](../docs/audit/deep-boundary/pixel/light-hint-2-phase-0.5-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-hint-2-phase-0.5.png](../docs/audit/deep-boundary/pixel/light-hint-2-phase-0.5.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-hint-2-phase-0.png](../docs/audit/deep-boundary/pixel/light-hint-2-phase-0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-hint-3-phase-0-geometry.json](../docs/audit/deep-boundary/pixel/light-hint-3-phase-0-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-hint-3-phase-0.5-geometry.json](../docs/audit/deep-boundary/pixel/light-hint-3-phase-0.5-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-hint-3-phase-0.5.png](../docs/audit/deep-boundary/pixel/light-hint-3-phase-0.5.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-hint-3-phase-0.png](../docs/audit/deep-boundary/pixel/light-hint-3-phase-0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-list-geometry.json](../docs/audit/deep-boundary/pixel/light-list-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-list.png](../docs/audit/deep-boundary/pixel/light-list.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-mcp-bottom-geometry.json](../docs/audit/deep-boundary/pixel/light-mcp-bottom-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-mcp-bottom.png](../docs/audit/deep-boundary/pixel/light-mcp-bottom.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-mcp-detail-geometry.json](../docs/audit/deep-boundary/pixel/light-mcp-detail-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-mcp-detail.png](../docs/audit/deep-boundary/pixel/light-mcp-detail.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-menu-keyboard-end-geometry.json](../docs/audit/deep-boundary/pixel/light-menu-keyboard-end-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-menu-keyboard-end.png](../docs/audit/deep-boundary/pixel/light-menu-keyboard-end.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-roles-popup-geometry.json](../docs/audit/deep-boundary/pixel/light-roles-popup-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-roles-popup.png](../docs/audit/deep-boundary/pixel/light-roles-popup.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-shadow-baseline-geometry.json](../docs/audit/deep-boundary/pixel/light-shadow-baseline-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-shadow-baseline.png](../docs/audit/deep-boundary/pixel/light-shadow-baseline.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-shadow-color-css.png](../docs/audit/deep-boundary/pixel/light-shadow-color-css.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-shadow-color-production.png](../docs/audit/deep-boundary/pixel/light-shadow-color-production.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-shadow-hidden-geometry.json](../docs/audit/deep-boundary/pixel/light-shadow-hidden-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-shadow-hidden.png](../docs/audit/deep-boundary/pixel/light-shadow-hidden.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-shadow-phase-0-radius-0-border-0-geometry.json](../docs/audit/deep-boundary/pixel/light-shadow-phase-0-radius-0-border-0-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-shadow-phase-0-radius-0-border-0.png](../docs/audit/deep-boundary/pixel/light-shadow-phase-0-radius-0-border-0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-shadow-phase-0-radius-0-border-1.0-geometry.json](../docs/audit/deep-boundary/pixel/light-shadow-phase-0-radius-0-border-1.0-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-shadow-phase-0-radius-0-border-1.0.png](../docs/audit/deep-boundary/pixel/light-shadow-phase-0-radius-0-border-1.0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-shadow-phase-0-radius-12.0-border-0-geometry.json](../docs/audit/deep-boundary/pixel/light-shadow-phase-0-radius-12.0-border-0-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-shadow-phase-0-radius-12.0-border-0.png](../docs/audit/deep-boundary/pixel/light-shadow-phase-0-radius-12.0-border-0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-shadow-phase-0-radius-12.0-border-1.0-geometry.json](../docs/audit/deep-boundary/pixel/light-shadow-phase-0-radius-12.0-border-1.0-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-shadow-phase-0-radius-12.0-border-1.0.png](../docs/audit/deep-boundary/pixel/light-shadow-phase-0-radius-12.0-border-1.0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-shadow-phase-0.5-radius-0-border-0-geometry.json](../docs/audit/deep-boundary/pixel/light-shadow-phase-0.5-radius-0-border-0-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-shadow-phase-0.5-radius-0-border-0.png](../docs/audit/deep-boundary/pixel/light-shadow-phase-0.5-radius-0-border-0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-shadow-phase-0.5-radius-0-border-1.0-geometry.json](../docs/audit/deep-boundary/pixel/light-shadow-phase-0.5-radius-0-border-1.0-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-shadow-phase-0.5-radius-0-border-1.0.png](../docs/audit/deep-boundary/pixel/light-shadow-phase-0.5-radius-0-border-1.0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-shadow-phase-0.5-radius-12.0-border-0-geometry.json](../docs/audit/deep-boundary/pixel/light-shadow-phase-0.5-radius-12.0-border-0-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-shadow-phase-0.5-radius-12.0-border-0.png](../docs/audit/deep-boundary/pixel/light-shadow-phase-0.5-radius-12.0-border-0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-shadow-phase-0.5-radius-12.0-border-1.0-geometry.json](../docs/audit/deep-boundary/pixel/light-shadow-phase-0.5-radius-12.0-border-1.0-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-shadow-phase-0.5-radius-12.0-border-1.0.png](../docs/audit/deep-boundary/pixel/light-shadow-phase-0.5-radius-12.0-border-1.0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-shadow-reference-left.png](../docs/audit/deep-boundary/pixel/light-shadow-reference-left.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-shadow-settings.json](../docs/audit/deep-boundary/pixel/light-shadow-settings.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-skill-detail-geometry.json](../docs/audit/deep-boundary/pixel/light-skill-detail-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-skill-detail.png](../docs/audit/deep-boundary/pixel/light-skill-detail.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-state-check-geometry.json](../docs/audit/deep-boundary/pixel/light-state-check-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-state-check.png](../docs/audit/deep-boundary/pixel/light-state-check.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/light-text-reference-left.png](../docs/audit/deep-boundary/pixel/light-text-reference-left.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/measurements.json](../docs/audit/deep-boundary/pixel/measurements.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/shadow-color-difference.json](../docs/audit/deep-boundary/pixel/shadow-color-difference.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/pixel/shadow-color.json](../docs/audit/deep-boundary/pixel/shadow-color.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/push-receipts.txt](../docs/audit/deep-boundary/push-receipts.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/qml-ime-dark.log](../docs/audit/deep-boundary/qml-ime-dark.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/qml-ime-light.log](../docs/audit/deep-boundary/qml-ime-light.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/qt-folder-download.log](../docs/audit/deep-boundary/qt-folder-download.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/qt-libs-download.log](../docs/audit/deep-boundary/qt-libs-download.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/qt-qml-download.log](../docs/audit/deep-boundary/qt-qml-download.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/deep-boundary/shadow-color.log](../docs/audit/deep-boundary/shadow-color.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/chooser-retry.log](../docs/audit/environment-closeout/chooser-retry.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/chooser.log](../docs/audit/environment-closeout/chooser.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/chooser.md](../docs/audit/environment-closeout/chooser.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/core-identity.log](../docs/audit/environment-closeout/core-identity.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/crash-1.log](../docs/audit/environment-closeout/crash-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/crash-2.log](../docs/audit/environment-closeout/crash-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/crash-3.log](../docs/audit/environment-closeout/crash-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/crash-4.log](../docs/audit/environment-closeout/crash-4.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/crash-5.log](../docs/audit/environment-closeout/crash-5.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/crash-exits.log](../docs/audit/environment-closeout/crash-exits.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/crash.md](../docs/audit/environment-closeout/crash.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/external.md](../docs/audit/environment-closeout/external.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/fcitx-daemon.log](../docs/audit/environment-closeout/fcitx-daemon.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/final.md](../docs/audit/environment-closeout/final.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/full.log](../docs/audit/environment-closeout/full.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/glib-runtime.log](../docs/audit/environment-closeout/glib-runtime.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/ime-abi.log](../docs/audit/environment-closeout/ime-abi.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/ime-system.log](../docs/audit/environment-closeout/ime-system.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/ime.log](../docs/audit/environment-closeout/ime.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/ime.md](../docs/audit/environment-closeout/ime.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/phase-measure.log](../docs/audit/environment-closeout/phase-measure.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/phase.log](../docs/audit/environment-closeout/phase.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/phase/dark-menu-shift-0.5.png](../docs/audit/environment-closeout/phase/dark-menu-shift-0.5.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/phase/dark-menu-shift-0.png](../docs/audit/environment-closeout/phase/dark-menu-shift-0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/phase/dark-menu-shift-1.png](../docs/audit/environment-closeout/phase/dark-menu-shift-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/phase/dark-skill-shift-0.5.png](../docs/audit/environment-closeout/phase/dark-skill-shift-0.5.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/phase/dark-skill-shift-0.png](../docs/audit/environment-closeout/phase/dark-skill-shift-0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/phase/dark-skill-shift-1.png](../docs/audit/environment-closeout/phase/dark-skill-shift-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/phase/deva-dark-menu-shift-0.5.png](../docs/audit/environment-closeout/phase/deva-dark-menu-shift-0.5.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/phase/deva-dark-menu-shift-0.png](../docs/audit/environment-closeout/phase/deva-dark-menu-shift-0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/phase/deva-dark-menu-shift-1.png](../docs/audit/environment-closeout/phase/deva-dark-menu-shift-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/phase/deva-dark-skill-shift-0.5.png](../docs/audit/environment-closeout/phase/deva-dark-skill-shift-0.5.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/phase/deva-dark-skill-shift-0.png](../docs/audit/environment-closeout/phase/deva-dark-skill-shift-0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/phase/deva-dark-skill-shift-1.png](../docs/audit/environment-closeout/phase/deva-dark-skill-shift-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/phase/deva-light-menu-shift-0.5.png](../docs/audit/environment-closeout/phase/deva-light-menu-shift-0.5.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/phase/deva-light-menu-shift-0.png](../docs/audit/environment-closeout/phase/deva-light-menu-shift-0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/phase/deva-light-menu-shift-1.png](../docs/audit/environment-closeout/phase/deva-light-menu-shift-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/phase/deva-light-skill-shift-0.5.png](../docs/audit/environment-closeout/phase/deva-light-skill-shift-0.5.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/phase/deva-light-skill-shift-0.png](../docs/audit/environment-closeout/phase/deva-light-skill-shift-0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/phase/deva-light-skill-shift-1.png](../docs/audit/environment-closeout/phase/deva-light-skill-shift-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/phase/light-menu-shift-0.5.png](../docs/audit/environment-closeout/phase/light-menu-shift-0.5.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/phase/light-menu-shift-0.png](../docs/audit/environment-closeout/phase/light-menu-shift-0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/phase/light-menu-shift-1.png](../docs/audit/environment-closeout/phase/light-menu-shift-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/phase/light-skill-shift-0.5.png](../docs/audit/environment-closeout/phase/light-skill-shift-0.5.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/phase/light-skill-shift-0.png](../docs/audit/environment-closeout/phase/light-skill-shift-0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/phase/light-skill-shift-1.png](../docs/audit/environment-closeout/phase/light-skill-shift-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/phase/phase-measurements.json](../docs/audit/environment-closeout/phase/phase-measurements.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/schemas-compiler.log](../docs/audit/environment-closeout/schemas-compiler.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/environment-closeout/schemas-download.log](../docs/audit/environment-closeout/schemas-download.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F01-search.txt](../docs/audit/evidence/F01-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F02-search.txt](../docs/audit/evidence/F02-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F03-search.txt](../docs/audit/evidence/F03-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F04-search.txt](../docs/audit/evidence/F04-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F05-search.txt](../docs/audit/evidence/F05-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F06-search.txt](../docs/audit/evidence/F06-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F07-search.txt](../docs/audit/evidence/F07-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F08-search.txt](../docs/audit/evidence/F08-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F09-search.txt](../docs/audit/evidence/F09-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F10-search.txt](../docs/audit/evidence/F10-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F11-search.txt](../docs/audit/evidence/F11-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F12-search.txt](../docs/audit/evidence/F12-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F13-search.txt](../docs/audit/evidence/F13-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F14-search.txt](../docs/audit/evidence/F14-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F15-search.txt](../docs/audit/evidence/F15-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F16-search.txt](../docs/audit/evidence/F16-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F17-search.txt](../docs/audit/evidence/F17-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F18-search.txt](../docs/audit/evidence/F18-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F19-search.txt](../docs/audit/evidence/F19-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F20-search.txt](../docs/audit/evidence/F20-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F21-search.txt](../docs/audit/evidence/F21-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F22-search.txt](../docs/audit/evidence/F22-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F23-search.txt](../docs/audit/evidence/F23-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F24-search.txt](../docs/audit/evidence/F24-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F25-search.txt](../docs/audit/evidence/F25-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F26-search.txt](../docs/audit/evidence/F26-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F27-search.txt](../docs/audit/evidence/F27-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F27b-search.txt](../docs/audit/evidence/F27b-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F28-search.txt](../docs/audit/evidence/F28-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F29-search.txt](../docs/audit/evidence/F29-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F30-search.txt](../docs/audit/evidence/F30-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F31-search.txt](../docs/audit/evidence/F31-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F32-search.txt](../docs/audit/evidence/F32-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F33-search.txt](../docs/audit/evidence/F33-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F34-search.txt](../docs/audit/evidence/F34-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F35-search.txt](../docs/audit/evidence/F35-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F36-search.txt](../docs/audit/evidence/F36-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F37-search.txt](../docs/audit/evidence/F37-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F38-search.txt](../docs/audit/evidence/F38-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F39-search.txt](../docs/audit/evidence/F39-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F40-search.txt](../docs/audit/evidence/F40-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F41-search.txt](../docs/audit/evidence/F41-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F42-search.txt](../docs/audit/evidence/F42-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F43-search.txt](../docs/audit/evidence/F43-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F44-search.txt](../docs/audit/evidence/F44-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F45-search.txt](../docs/audit/evidence/F45-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F46-search.txt](../docs/audit/evidence/F46-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F47-search.txt](../docs/audit/evidence/F47-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F48-search.txt](../docs/audit/evidence/F48-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F49-search.txt](../docs/audit/evidence/F49-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F50-search.txt](../docs/audit/evidence/F50-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F51-search.txt](../docs/audit/evidence/F51-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F52-search.txt](../docs/audit/evidence/F52-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F53-search.txt](../docs/audit/evidence/F53-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F54-search.txt](../docs/audit/evidence/F54-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F55-search.txt](../docs/audit/evidence/F55-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F56-search.txt](../docs/audit/evidence/F56-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F57-search.txt](../docs/audit/evidence/F57-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F58-search.txt](../docs/audit/evidence/F58-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F59-search.txt](../docs/audit/evidence/F59-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F60-search.txt](../docs/audit/evidence/F60-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F61-search.txt](../docs/audit/evidence/F61-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F62-search.txt](../docs/audit/evidence/F62-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F63-search.txt](../docs/audit/evidence/F63-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F64-search.txt](../docs/audit/evidence/F64-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F65-search.txt](../docs/audit/evidence/F65-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F66-search.txt](../docs/audit/evidence/F66-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F67-search.txt](../docs/audit/evidence/F67-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F68-search.txt](../docs/audit/evidence/F68-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F69-search.txt](../docs/audit/evidence/F69-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F70-search.txt](../docs/audit/evidence/F70-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F71-search.txt](../docs/audit/evidence/F71-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F72-search.txt](../docs/audit/evidence/F72-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F73-search.txt](../docs/audit/evidence/F73-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F74-search.txt](../docs/audit/evidence/F74-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F75-search.txt](../docs/audit/evidence/F75-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F76-search.txt](../docs/audit/evidence/F76-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F77-search.txt](../docs/audit/evidence/F77-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F78-search.txt](../docs/audit/evidence/F78-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F79-search.txt](../docs/audit/evidence/F79-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F80-search.txt](../docs/audit/evidence/F80-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F81-search.txt](../docs/audit/evidence/F81-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F82-search.txt](../docs/audit/evidence/F82-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F83-search.txt](../docs/audit/evidence/F83-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F84-search.txt](../docs/audit/evidence/F84-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F85-search.txt](../docs/audit/evidence/F85-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F86-search.txt](../docs/audit/evidence/F86-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F87-search.txt](../docs/audit/evidence/F87-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/F88-search.txt](../docs/audit/evidence/F88-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/application-menu-deva-search.txt](../docs/audit/evidence/application-menu-deva-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/artifact-manifest.json](../docs/audit/evidence/artifact-manifest.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/bots-ui.json](../docs/audit/evidence/bots-ui.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/bots-ui.log](../docs/audit/evidence/bots-ui.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/compact-ui.json](../docs/audit/evidence/compact-ui.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/compact-ui.log](../docs/audit/evidence/compact-ui.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/compat-recheck.log](../docs/audit/evidence/compat-recheck.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/cron-timer.json](../docs/audit/evidence/cron-timer.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/cron-timer.log](../docs/audit/evidence/cron-timer.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/diagnostics-panel-deva-search.txt](../docs/audit/evidence/diagnostics-panel-deva-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/final-regression.json](../docs/audit/evidence/final-regression.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/former-59.json](../docs/audit/evidence/former-59.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/layout-before.log](../docs/audit/evidence/layout-before.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/mentions-ui.json](../docs/audit/evidence/mentions-ui.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/mentions-ui.log](../docs/audit/evidence/mentions-ui.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/menu-edges.json](../docs/audit/evidence/menu-edges.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/menu-edges.log](../docs/audit/evidence/menu-edges.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/parity-overwrite.diff](../docs/audit/evidence/parity-overwrite.diff) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/phase-measurements.json](../docs/audit/evidence/phase-measurements.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/proxy-routes.json](../docs/audit/evidence/proxy-routes.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/proxy-routes.log](../docs/audit/evidence/proxy-routes.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/push-manifest.json](../docs/audit/evidence/push-manifest.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/pytest-final.log](../docs/audit/evidence/pytest-final.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/reference-drift.json](../docs/audit/evidence/reference-drift.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/source-inventory.json](../docs/audit/evidence/source-inventory.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/tasks-ui.json](../docs/audit/evidence/tasks-ui.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/tasks-ui.log](../docs/audit/evidence/tasks-ui.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/tests-since-handoff.diff](../docs/audit/evidence/tests-since-handoff.diff) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/tray-probe.log](../docs/audit/evidence/tray-probe.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/unread-attention.json](../docs/audit/evidence/unread-attention.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/unread-attention.log](../docs/audit/evidence/unread-attention.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/unverified-compatibility.diff](../docs/audit/evidence/unverified-compatibility.diff) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/evidence/voice-deva-search.txt](../docs/audit/evidence/voice-deva-search.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/extensions-calibration.md](../docs/audit/extensions-calibration.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/extensions-exact.md](../docs/audit/extensions-exact.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/extensions-final.md](../docs/audit/extensions-final.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/extensions-finish-worklog.md](../docs/audit/extensions-finish-worklog.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/extensions-os.md](../docs/audit/extensions-os.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/extensions-parity.md](../docs/audit/extensions-parity.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/extensions-roles.md](../docs/audit/extensions-roles.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/extensions-rounding.md](../docs/audit/extensions-rounding.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/extensions-runtime-parity.md](../docs/audit/extensions-runtime-parity.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/extensions-shell-final.md](../docs/audit/extensions-shell-final.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/extensions-shell.md](../docs/audit/extensions-shell.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/extensions-typeahead.md](../docs/audit/extensions-typeahead.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/feature-closeout-current.md](../docs/audit/feature-closeout-current.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/feature-parity-gap.json](../docs/audit/feature-parity-gap.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/feature-parity-gap.md](../docs/audit/feature-parity-gap.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/artifacts.json](../docs/audit/final-four/artifacts.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/baseline.md](../docs/audit/final-four/baseline.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/channels.log](../docs/audit/final-four/channels.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/channels.md](../docs/audit/final-four/channels.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/decision-final.log](../docs/audit/final-four/decision-final.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/decision-followup.log](../docs/audit/final-four/decision-followup.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/decision-manual.log](../docs/audit/final-four/decision-manual.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/decision.log](../docs/audit/final-four/decision.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/decision.md](../docs/audit/final-four/decision.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/external-residual.diff](../docs/audit/final-four/external-residual.diff) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/full.log](../docs/audit/final-four/full.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/gc.log](../docs/audit/final-four/gc.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/gc.md](../docs/audit/final-four/gc.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/import-alone.log](../docs/audit/final-four/import-alone.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/member-creation-rules.log](../docs/audit/final-four/member-creation-rules.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/member-folder.log](../docs/audit/final-four/member-folder.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/member-followup-tests.log](../docs/audit/final-four/member-followup-tests.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/member-inventory.md](../docs/audit/final-four/member-inventory.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/member-tests.log](../docs/audit/final-four/member-tests.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/member-tools-final.log](../docs/audit/final-four/member-tools-final.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/member-tools.log](../docs/audit/final-four/member-tools.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/members.log](../docs/audit/final-four/members.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/missing-model.log](../docs/audit/final-four/missing-model.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/pre-report-status.txt](../docs/audit/final-four/pre-report-status.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/pushes.md](../docs/audit/final-four/pushes.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/regression-634db76-interrupted.log](../docs/audit/final-four/regression-634db76-interrupted.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/regression-final.log](../docs/audit/final-four/regression-final.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/regression-sha.txt](../docs/audit/final-four/regression-sha.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/report.md](../docs/audit/final-four/report.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/residual.diff](../docs/audit/final-four/residual.diff) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/result.json](../docs/audit/final-four/result.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/ui-evidence.zip](../docs/audit/final-four/ui-evidence.zip) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-four/webpush-payload.log](../docs/audit/final-four/webpush-payload.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-port-bots.md](../docs/audit/final-port-bots.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-port-compact.md](../docs/audit/final-port-compact.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-port-mentions.md](../docs/audit/final-port-mentions.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-port-network.md](../docs/audit/final-port-network.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-port-pushes.md](../docs/audit/final-port-pushes.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-port-report.md](../docs/audit/final-port-report.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-port-single-instance.md](../docs/audit/final-port-single-instance.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-port-tasks.md](../docs/audit/final-port-tasks.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-port-tray.md](../docs/audit/final-port-tray.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/final-port-unread.md](../docs/audit/final-port-unread.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/full-ime/REPORT.md](../docs/audit/full-ime/REPORT.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/full-ime/dark-commit.png](../docs/audit/full-ime/dark-commit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/full-ime/dark-preedit.png](../docs/audit/full-ime/dark-preedit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/full-ime/dark-readback.json](../docs/audit/full-ime/dark-readback.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/full-ime/dark-session.json](../docs/audit/full-ime/dark-session.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/full-ime/fcitx-dark.log](../docs/audit/full-ime/fcitx-dark.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/full-ime/fcitx-light.log](../docs/audit/full-ime/fcitx-light.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/full-ime/final-tests.exit](../docs/audit/full-ime/final-tests.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/full-ime/final-tests.log](../docs/audit/full-ime/final-tests.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/full-ime/first-no-model.log](../docs/audit/full-ime/first-no-model.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/full-ime/full.log](../docs/audit/full-ime/full.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/full-ime/ime-dark-dbus.log](../docs/audit/full-ime/ime-dark-dbus.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/full-ime/ime-light-dbus.log](../docs/audit/full-ime/ime-light-dbus.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/full-ime/light-commit.png](../docs/audit/full-ime/light-commit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/full-ime/light-preedit.png](../docs/audit/full-ime/light-preedit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/full-ime/light-readback.json](../docs/audit/full-ime/light-readback.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/full-ime/light-session.json](../docs/audit/full-ime/light-session.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/full-ime/qml-dark.log](../docs/audit/full-ime/qml-dark.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/full-ime/qml-ime-dark-commit.png](../docs/audit/full-ime/qml-ime-dark-commit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/full-ime/qml-ime-dark-preedit.png](../docs/audit/full-ime/qml-ime-dark-preedit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/full-ime/qml-ime-dark-readback.json](../docs/audit/full-ime/qml-ime-dark-readback.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/full-ime/qml-light.log](../docs/audit/full-ime/qml-light.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/full-ime/svg-download.log](../docs/audit/full-ime/svg-download.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/full-ime/verification.json](../docs/audit/full-ime/verification.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/AI.md](../docs/audit/git-advanced/AI.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/CLOSEOUT.md](../docs/audit/git-advanced/CLOSEOUT.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/FORCE.md](../docs/audit/git-advanced/FORCE.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/GEOMETRY.md](../docs/audit/git-advanced/GEOMETRY.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/IDENTITY.md](../docs/audit/git-advanced/IDENTITY.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/MERGE.md](../docs/audit/git-advanced/MERGE.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/PUSHES.txt](../docs/audit/git-advanced/PUSHES.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/REACHABILITY.md](../docs/audit/git-advanced/REACHABILITY.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/REMOTE.md](../docs/audit/git-advanced/REMOTE.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/RESULT.md](../docs/audit/git-advanced/RESULT.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/ai-dark-running.png](../docs/audit/git-advanced/ai-dark-running.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/ai-dark-stopped.png](../docs/audit/git-advanced/ai-dark-stopped.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/ai-dark.json](../docs/audit/git-advanced/ai-dark.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/ai-dark.log](../docs/audit/git-advanced/ai-dark.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/ai-light-running.png](../docs/audit/git-advanced/ai-light-running.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/ai-light-stopped.png](../docs/audit/git-advanced/ai-light-stopped.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/ai-light.json](../docs/audit/git-advanced/ai-light.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/ai-light.log](../docs/audit/git-advanced/ai-light.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/closeout-baseline.txt](../docs/audit/git-advanced/closeout-baseline.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/closeout-evidence-check.json](../docs/audit/git-advanced/closeout-evidence-check.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/closeout-manifest.json](../docs/audit/git-advanced/closeout-manifest.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/closeout-push.log](../docs/audit/git-advanced/closeout-push.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/closeout-remote.txt](../docs/audit/git-advanced/closeout-remote.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/force-dark-confirm.png](../docs/audit/git-advanced/force-dark-confirm.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/force-dark.json](../docs/audit/git-advanced/force-dark.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/force-dark.log](../docs/audit/git-advanced/force-dark.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/force-light-confirm.png](../docs/audit/git-advanced/force-light-confirm.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/force-light.json](../docs/audit/git-advanced/force-light.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/force-light.log](../docs/audit/git-advanced/force-light.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/identity-dark-missing.png](../docs/audit/git-advanced/identity-dark-missing.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/identity-dark-scope.png](../docs/audit/git-advanced/identity-dark-scope.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/identity-dark.json](../docs/audit/git-advanced/identity-dark.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/identity-dark.log](../docs/audit/git-advanced/identity-dark.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/identity-light-missing.png](../docs/audit/git-advanced/identity-light-missing.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/identity-light-scope.png](../docs/audit/git-advanced/identity-light-scope.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/identity-light.json](../docs/audit/git-advanced/identity-light.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/identity-light.log](../docs/audit/git-advanced/identity-light.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/interruption-429-note.md](../docs/audit/git-advanced/interruption-429-note.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/merge-dark-conflict.png](../docs/audit/git-advanced/merge-dark-conflict.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/merge-dark.json](../docs/audit/git-advanced/merge-dark.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/merge-dark.log](../docs/audit/git-advanced/merge-dark.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/merge-light-conflict.png](../docs/audit/git-advanced/merge-light-conflict.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/merge-light.json](../docs/audit/git-advanced/merge-light.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/merge-light.log](../docs/audit/git-advanced/merge-light.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/pytest-closeout-result.json](../docs/audit/git-advanced/pytest-closeout-result.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/pytest-closeout.log](../docs/audit/git-advanced/pytest-closeout.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/pytest-final.log](../docs/audit/git-advanced/pytest-final.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/pytest-interrupted-143.log](../docs/audit/git-advanced/pytest-interrupted-143.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/reach-dark-branches.png](../docs/audit/git-advanced/reach-dark-branches.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/reach-dark-main.png](../docs/audit/git-advanced/reach-dark-main.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/reach-dark.json](../docs/audit/git-advanced/reach-dark.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/reach-dark.log](../docs/audit/git-advanced/reach-dark.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/reach-light-branches.png](../docs/audit/git-advanced/reach-light-branches.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/reach-light-main.png](../docs/audit/git-advanced/reach-light-main.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/reach-light.json](../docs/audit/git-advanced/reach-light.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/reach-light.log](../docs/audit/git-advanced/reach-light.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/remote-dark-confirm.png](../docs/audit/git-advanced/remote-dark-confirm.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/remote-dark-failure.png](../docs/audit/git-advanced/remote-dark-failure.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/remote-dark.json](../docs/audit/git-advanced/remote-dark.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/remote-dark.log](../docs/audit/git-advanced/remote-dark.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/remote-light-confirm.png](../docs/audit/git-advanced/remote-light-confirm.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/remote-light-failure.png](../docs/audit/git-advanced/remote-light-failure.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/remote-light.json](../docs/audit/git-advanced/remote-light.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-advanced/remote-light.log](../docs/audit/git-advanced/remote-light.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/REPORT.md](../docs/audit/git-display/REPORT.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/SHA256SUMS.json](../docs/audit/git-display/SHA256SUMS.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/after-dark-bots-shared-buttons-full.png](../docs/audit/git-display/after-dark-bots-shared-buttons-full.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/after-dark-bots-shared-buttons.png](../docs/audit/git-display/after-dark-bots-shared-buttons.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/after-dark-git-empty-full.png](../docs/audit/git-display/after-dark-git-empty-full.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/after-dark-git-empty.png](../docs/audit/git-display/after-dark-git-empty.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/after-dark-git-focused-full.png](../docs/audit/git-display/after-dark-git-focused-full.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/after-dark-git-focused.png](../docs/audit/git-display/after-dark-git-focused.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/after-dark-git-full.png](../docs/audit/git-display/after-dark-git-full.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/after-dark-git-interacted-full.png](../docs/audit/git-display/after-dark-git-interacted-full.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/after-dark-git-interacted.png](../docs/audit/git-display/after-dark-git-interacted.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/after-dark-git.png](../docs/audit/git-display/after-dark-git.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/after-dark-warning-full.png](../docs/audit/git-display/after-dark-warning-full.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/after-dark-warning-strip.png](../docs/audit/git-display/after-dark-warning-strip.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/after-dark-warning.png](../docs/audit/git-display/after-dark-warning.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/after-dark.json](../docs/audit/git-display/after-dark.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/after-dark.log](../docs/audit/git-display/after-dark.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/after-light-bots-shared-buttons-full.png](../docs/audit/git-display/after-light-bots-shared-buttons-full.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/after-light-bots-shared-buttons.png](../docs/audit/git-display/after-light-bots-shared-buttons.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/after-light-git-empty-full.png](../docs/audit/git-display/after-light-git-empty-full.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/after-light-git-empty.png](../docs/audit/git-display/after-light-git-empty.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/after-light-git-focused-full.png](../docs/audit/git-display/after-light-git-focused-full.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/after-light-git-focused.png](../docs/audit/git-display/after-light-git-focused.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/after-light-git-full.png](../docs/audit/git-display/after-light-git-full.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/after-light-git-interacted-full.png](../docs/audit/git-display/after-light-git-interacted-full.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/after-light-git-interacted.png](../docs/audit/git-display/after-light-git-interacted.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/after-light-git.png](../docs/audit/git-display/after-light-git.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/after-light-warning-full.png](../docs/audit/git-display/after-light-warning-full.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/after-light-warning-strip.png](../docs/audit/git-display/after-light-warning-strip.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/after-light-warning.png](../docs/audit/git-display/after-light-warning.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/after-light.json](../docs/audit/git-display/after-light.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/after-light.log](../docs/audit/git-display/after-light.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/before-dark-git-full.png](../docs/audit/git-display/before-dark-git-full.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/before-dark-git.png](../docs/audit/git-display/before-dark-git.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/before-dark-warning-full.png](../docs/audit/git-display/before-dark-warning-full.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/before-dark-warning-strip.png](../docs/audit/git-display/before-dark-warning-strip.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/before-dark-warning.png](../docs/audit/git-display/before-dark-warning.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/before-dark.json](../docs/audit/git-display/before-dark.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/before-dark.log](../docs/audit/git-display/before-dark.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/before-light-git-full.png](../docs/audit/git-display/before-light-git-full.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/before-light-git.png](../docs/audit/git-display/before-light-git.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/before-light-warning-full.png](../docs/audit/git-display/before-light-warning-full.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/before-light-warning-strip.png](../docs/audit/git-display/before-light-warning-strip.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/before-light-warning.png](../docs/audit/git-display/before-light-warning.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/before-light.json](../docs/audit/git-display/before-light.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/before-light.log](../docs/audit/git-display/before-light.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/original-css-dark.json](../docs/audit/git-display/original-css-dark.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/original-css-dark.png](../docs/audit/git-display/original-css-dark.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/original-css-light.json](../docs/audit/git-display/original-css-light.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/original-css-light.png](../docs/audit/git-display/original-css-light.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/original-css-render.log](../docs/audit/git-display/original-css-render.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/pixels.json](../docs/audit/git-display/pixels.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/pytest-full.log](../docs/audit/git-display/pytest-full.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/pytest-session-result.json](../docs/audit/git-display/pytest-session-result.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/user-images.json](../docs/audit/git-display/user-images.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-display/verification.json](../docs/audit/git-display/verification.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/BRANCHES.md](../docs/audit/git-upstream/BRANCHES.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/DIFFERENCES.md](../docs/audit/git-upstream/DIFFERENCES.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/GitWidget.diff](../docs/audit/git-upstream/GitWidget.diff) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/ModelSettings.diff](../docs/audit/git-upstream/ModelSettings.diff) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/PUSHES.txt](../docs/audit/git-upstream/PUSHES.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/RESULT.md](../docs/audit/git-upstream/RESULT.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/VERSIONS.md](../docs/audit/git-upstream/VERSIONS.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/after-dark-branches.png](../docs/audit/git-upstream/after-dark-branches.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/after-dark-empty.png](../docs/audit/git-upstream/after-dark-empty.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/after-dark-long-list.png](../docs/audit/git-upstream/after-dark-long-list.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/after-dark-main.png](../docs/audit/git-upstream/after-dark-main.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/after-dark-scrolled.png](../docs/audit/git-upstream/after-dark-scrolled.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/after-dark.json](../docs/audit/git-upstream/after-dark.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/after-dark.log](../docs/audit/git-upstream/after-dark.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/after-light-branches.png](../docs/audit/git-upstream/after-light-branches.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/after-light-empty.png](../docs/audit/git-upstream/after-light-empty.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/after-light-long-list.png](../docs/audit/git-upstream/after-light-long-list.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/after-light-main.png](../docs/audit/git-upstream/after-light-main.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/after-light-scrolled.png](../docs/audit/git-upstream/after-light-scrolled.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/after-light.json](../docs/audit/git-upstream/after-light.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/after-light.log](../docs/audit/git-upstream/after-light.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/before-dark-branches.png](../docs/audit/git-upstream/before-dark-branches.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/before-dark-main.png](../docs/audit/git-upstream/before-dark-main.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/before-dark.json](../docs/audit/git-upstream/before-dark.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/before-dark.log](../docs/audit/git-upstream/before-dark.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/before-light-branches.png](../docs/audit/git-upstream/before-light-branches.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/before-light-main.png](../docs/audit/git-upstream/before-light-main.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/before-light.json](../docs/audit/git-upstream/before-light.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/before-light.log](../docs/audit/git-upstream/before-light.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/branch-samples.json](../docs/audit/git-upstream/branch-samples.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/clone.log](../docs/audit/git-upstream/clone.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/final-version-readback.json](../docs/audit/git-upstream/final-version-readback.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/focused-samples.json](../docs/audit/git-upstream/focused-samples.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/focused/dark-branches.png](../docs/audit/git-upstream/focused/dark-branches.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/focused/dark-commit-filled.png](../docs/audit/git-upstream/focused/dark-commit-filled.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/focused/dark-commit.png](../docs/audit/git-upstream/focused/dark-commit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/focused/dark-created.png](../docs/audit/git-upstream/focused/dark-created.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/focused/dark-interaction.json](../docs/audit/git-upstream/focused/dark-interaction.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/focused/dark-menu.png](../docs/audit/git-upstream/focused/dark-menu.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/focused/dark-runtime.log](../docs/audit/git-upstream/focused/dark-runtime.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/focused/dark-warning.png](../docs/audit/git-upstream/focused/dark-warning.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/focused/light-branches.png](../docs/audit/git-upstream/focused/light-branches.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/focused/light-commit-filled.png](../docs/audit/git-upstream/focused/light-commit-filled.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/focused/light-commit.png](../docs/audit/git-upstream/focused/light-commit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/focused/light-created.png](../docs/audit/git-upstream/focused/light-created.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/focused/light-interaction.json](../docs/audit/git-upstream/focused/light-interaction.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/focused/light-menu.png](../docs/audit/git-upstream/focused/light-menu.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/focused/light-runtime.log](../docs/audit/git-upstream/focused/light-runtime.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/focused/light-warning.png](../docs/audit/git-upstream/focused/light-warning.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/page-samples.json](../docs/audit/git-upstream/page-samples.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/pytest-final.log](../docs/audit/git-upstream/pytest-final.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/pytest-full.log](../docs/audit/git-upstream/pytest-full.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-after/dark-branches.png](../docs/audit/git-upstream/style-after/dark-branches.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-after/dark-commit.png](../docs/audit/git-upstream/style-after/dark-commit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-after/dark-created.png](../docs/audit/git-upstream/style-after/dark-created.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-after/dark-interaction.json](../docs/audit/git-upstream/style-after/dark-interaction.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-after/dark-menu.png](../docs/audit/git-upstream/style-after/dark-menu.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-after/dark-runtime.log](../docs/audit/git-upstream/style-after/dark-runtime.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-after/dark-warning.png](../docs/audit/git-upstream/style-after/dark-warning.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-after/light-branches.png](../docs/audit/git-upstream/style-after/light-branches.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-after/light-commit.png](../docs/audit/git-upstream/style-after/light-commit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-after/light-created.png](../docs/audit/git-upstream/style-after/light-created.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-after/light-interaction.json](../docs/audit/git-upstream/style-after/light-interaction.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-after/light-menu.png](../docs/audit/git-upstream/style-after/light-menu.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-after/light-runtime.log](../docs/audit/git-upstream/style-after/light-runtime.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-after/light-warning.png](../docs/audit/git-upstream/style-after/light-warning.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-before/dark-branches.png](../docs/audit/git-upstream/style-before/dark-branches.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-before/dark-commit.png](../docs/audit/git-upstream/style-before/dark-commit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-before/dark-created.png](../docs/audit/git-upstream/style-before/dark-created.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-before/dark-interaction.json](../docs/audit/git-upstream/style-before/dark-interaction.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-before/dark-menu.png](../docs/audit/git-upstream/style-before/dark-menu.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-before/dark-runtime.log](../docs/audit/git-upstream/style-before/dark-runtime.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-before/dark-warning.png](../docs/audit/git-upstream/style-before/dark-warning.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-before/light-branches.png](../docs/audit/git-upstream/style-before/light-branches.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-before/light-commit.png](../docs/audit/git-upstream/style-before/light-commit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-before/light-created.png](../docs/audit/git-upstream/style-before/light-created.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-before/light-interaction.json](../docs/audit/git-upstream/style-before/light-interaction.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-before/light-menu.png](../docs/audit/git-upstream/style-before/light-menu.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-before/light-runtime.log](../docs/audit/git-upstream/style-before/light-runtime.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-before/light-warning.png](../docs/audit/git-upstream/style-before/light-warning.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-final/dark-branches.png](../docs/audit/git-upstream/style-final/dark-branches.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-final/dark-commit.png](../docs/audit/git-upstream/style-final/dark-commit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-final/dark-created.png](../docs/audit/git-upstream/style-final/dark-created.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-final/dark-interaction.json](../docs/audit/git-upstream/style-final/dark-interaction.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-final/dark-menu.png](../docs/audit/git-upstream/style-final/dark-menu.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-final/dark-runtime.log](../docs/audit/git-upstream/style-final/dark-runtime.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-final/dark-warning.png](../docs/audit/git-upstream/style-final/dark-warning.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-final/light-branches.png](../docs/audit/git-upstream/style-final/light-branches.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-final/light-commit.png](../docs/audit/git-upstream/style-final/light-commit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-final/light-created.png](../docs/audit/git-upstream/style-final/light-created.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-final/light-interaction.json](../docs/audit/git-upstream/style-final/light-interaction.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-final/light-menu.png](../docs/audit/git-upstream/style-final/light-menu.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-final/light-runtime.log](../docs/audit/git-upstream/style-final/light-runtime.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/style-final/light-warning.png](../docs/audit/git-upstream/style-final/light-warning.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/upstream-since-0.1.16.txt](../docs/audit/git-upstream/upstream-since-0.1.16.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-upstream/upstream.json](../docs/audit/git-upstream/upstream.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-version/DELIVERY.md](../docs/audit/git-version/DELIVERY.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-version/VERSION.md](../docs/audit/git-version/VERSION.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-version/baseline-recheck.json](../docs/audit/git-version/baseline-recheck.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-version/dark-branches.png](../docs/audit/git-version/dark-branches.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-version/dark-commit.png](../docs/audit/git-version/dark-commit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-version/dark-created.png](../docs/audit/git-version/dark-created.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-version/dark-interaction.json](../docs/audit/git-version/dark-interaction.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-version/dark-menu.png](../docs/audit/git-version/dark-menu.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-version/dark-runtime.log](../docs/audit/git-version/dark-runtime.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-version/dark-warning.png](../docs/audit/git-version/dark-warning.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-version/final-focused.log](../docs/audit/git-version/final-focused.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-version/full-regression.log](../docs/audit/git-version/full-regression.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-version/light-branches.png](../docs/audit/git-version/light-branches.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-version/light-commit.png](../docs/audit/git-version/light-commit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-version/light-created.png](../docs/audit/git-version/light-created.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-version/light-interaction.json](../docs/audit/git-version/light-interaction.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-version/light-menu.png](../docs/audit/git-version/light-menu.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-version/light-runtime.log](../docs/audit/git-version/light-runtime.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-version/light-warning.png](../docs/audit/git-version/light-warning.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-version/original-files-sha256.json](../docs/audit/git-version/original-files-sha256.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-version/original-version.diff](../docs/audit/git-version/original-version.diff) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-version/port-version.txt](../docs/audit/git-version/port-version.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-version/regression-final.log](../docs/audit/git-version/regression-final.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-version/regression-valid.log](../docs/audit/git-version/regression-valid.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-version/regression.log](../docs/audit/git-version/regression.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-version/samples.json](../docs/audit/git-version/samples.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-version/v0.1.16-changed-files.txt](../docs/audit/git-version/v0.1.16-changed-files.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-version/v0.1.17-changed-files.txt](../docs/audit/git-version/v0.1.17-changed-files.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-version/verification.json](../docs/audit/git-version/verification.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/git-version/version-commands.txt](../docs/audit/git-version/version-commands.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/icon-dpi.md](../docs/audit/icon-dpi.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/icon-extension-fix.md](../docs/audit/icon-extension-fix.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/member-task-close/external-personas.diff](../docs/audit/member-task-close/external-personas.diff) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/member-task-close/external-status.txt](../docs/audit/member-task-close/external-status.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/member-task-close/full.log](../docs/audit/member-task-close/full.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/member-task-close/history.txt](../docs/audit/member-task-close/history.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/member-task-close/members-tests.log](../docs/audit/member-task-close/members-tests.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/member-task-close/members-ui.log](../docs/audit/member-task-close/members-ui.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/member-task-close/members.md](../docs/audit/member-task-close/members.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/member-task-close/pushes.txt](../docs/audit/member-task-close/pushes.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/member-task-close/result.md](../docs/audit/member-task-close/result.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/member-task-close/rewind-boundary.log](../docs/audit/member-task-close/rewind-boundary.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/member-task-close/rewind-ui.log](../docs/audit/member-task-close/rewind-ui.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/member-task-close/rewind.md](../docs/audit/member-task-close/rewind.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/member-task-close/source-manifest.json](../docs/audit/member-task-close/source-manifest.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/member-task-close/targeted.log](../docs/audit/member-task-close/targeted.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/member-task-close/tasks-ui.log](../docs/audit/member-task-close/tasks-ui.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/member-task-close/tasks.md](../docs/audit/member-task-close/tasks.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/multi-selection-performance.md](../docs/audit/multi-selection-performance.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/abi.md](../docs/audit/next-boundary/abi.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/blur-parameters.json](../docs/audit/next-boundary/blur-parameters.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/build-tools.log](../docs/audit/next-boundary/build-tools.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/crash-1.exit](../docs/audit/next-boundary/crash-1.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/crash-1.log](../docs/audit/next-boundary/crash-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/crash-2.exit](../docs/audit/next-boundary/crash-2.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/crash-2.log](../docs/audit/next-boundary/crash-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/crash-3.exit](../docs/audit/next-boundary/crash-3.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/crash-3.log](../docs/audit/next-boundary/crash-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/crash.md](../docs/audit/next-boundary/crash.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/dark-commit.png](../docs/audit/next-boundary/dark-commit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/dark-preedit.png](../docs/audit/next-boundary/dark-preedit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/dark-readback.json](../docs/audit/next-boundary/dark-readback.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/dark-roundtrip.png](../docs/audit/next-boundary/dark-roundtrip.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/dark-session.json](../docs/audit/next-boundary/dark-session.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/ecm-download.log](../docs/audit/next-boundary/ecm-download.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/fcitx-configure-2.log](../docs/audit/next-boundary/fcitx-configure-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/fcitx-configure-3.log](../docs/audit/next-boundary/fcitx-configure-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/fcitx-configure-4.log](../docs/audit/next-boundary/fcitx-configure-4.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/fcitx-configure-5.log](../docs/audit/next-boundary/fcitx-configure-5.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/fcitx-configure-final.log](../docs/audit/next-boundary/fcitx-configure-final.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/fcitx-configure.log](../docs/audit/next-boundary/fcitx-configure.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/fcitx-dark.log](../docs/audit/next-boundary/fcitx-dark.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/fcitx-dev-download.log](../docs/audit/next-boundary/fcitx-dev-download.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/fcitx-light.log](../docs/audit/next-boundary/fcitx-light.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/fcitx-sdk-blocker.log](../docs/audit/next-boundary/fcitx-sdk-blocker.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/fcitx-utils-download.log](../docs/audit/next-boundary/fcitx-utils-download.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/final.md](../docs/audit/next-boundary/final.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/full.exit](../docs/audit/next-boundary/full.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/full.log](../docs/audit/next-boundary/full.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/http-request-35299.json](../docs/audit/next-boundary/http-request-35299.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/http-request-40987.json](../docs/audit/next-boundary/http-request-40987.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/http-request-42037.json](../docs/audit/next-boundary/http-request-42037.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/http-request-45419.json](../docs/audit/next-boundary/http-request-45419.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/ime-dark-dbus.log](../docs/audit/next-boundary/ime-dark-dbus.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/ime-light-dbus.log](../docs/audit/next-boundary/ime-light-dbus.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/light-commit.png](../docs/audit/next-boundary/light-commit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/light-preedit.png](../docs/audit/next-boundary/light-preedit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/light-readback.json](../docs/audit/next-boundary/light-readback.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/light-roundtrip.png](../docs/audit/next-boundary/light-roundtrip.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/light-session.json](../docs/audit/next-boundary/light-session.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/local-turn.md](../docs/audit/next-boundary/local-turn.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/pixel.md](../docs/audit/next-boundary/pixel.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/plugin-inventory.log](../docs/audit/next-boundary/plugin-inventory.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/qml-core-gdb.log](../docs/audit/next-boundary/qml-core-gdb.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/qml-dark.log](../docs/audit/next-boundary/qml-dark.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/qml-light.log](../docs/audit/next-boundary/qml-light.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/qt-sdk-fetch.log](../docs/audit/next-boundary/qt-sdk-fetch.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/qt-sdk.log](../docs/audit/next-boundary/qt-sdk.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/sources/SkBlurMask.cpp](../docs/audit/next-boundary/sources/SkBlurMask.cpp) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/sources/box_painter_base.cc](../docs/audit/next-boundary/sources/box_painter_base.cc) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/sources/chromium-DEPS](../docs/audit/next-boundary/sources/chromium-DEPS) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/sources/draw_looper.cc](../docs/audit/next-boundary/sources/draw_looper.cc) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/sources/draw_looper_builder.cc](../docs/audit/next-boundary/sources/draw_looper_builder.cc) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/sources/electron-DEPS](../docs/audit/next-boundary/sources/electron-DEPS) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/sources/skia_utils.h](../docs/audit/next-boundary/sources/skia_utils.h) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/sources/urls.json](../docs/audit/next-boundary/sources/urls.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/next-boundary/xcb-download.log](../docs/audit/next-boundary/xcb-download.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/order-bisection/RESULTS.md](../docs/audit/order-bisection/RESULTS.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/order-bisection/bot-first.log](../docs/audit/order-bisection/bot-first.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/order-bisection/bot-second.log](../docs/audit/order-bisection/bot-second.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/order-bisection/cancel-isolated.exit](../docs/audit/order-bisection/cancel-isolated.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/order-bisection/cancel-isolated.log](../docs/audit/order-bisection/cancel-isolated.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/order-bisection/collection-format-error.log](../docs/audit/order-bisection/collection-format-error.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/order-bisection/doc-fix.log](../docs/audit/order-bisection/doc-fix.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/order-bisection/plan.json](../docs/audit/order-bisection/plan.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/order-bisection/qml-first.log](../docs/audit/order-bisection/qml-first.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/order-bisection/qml-second.log](../docs/audit/order-bisection/qml-second.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/order-bisection/results.json](../docs/audit/order-bisection/results.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/order-bisection/runner.log](../docs/audit/order-bisection/runner.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/parity-close/baseline.txt](../docs/audit/parity-close/baseline.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/parity-close/bot-isolation.log](../docs/audit/parity-close/bot-isolation.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/parity-close/bots-dark.png](../docs/audit/parity-close/bots-dark.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/parity-close/bots-light.png](../docs/audit/parity-close/bots-light.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/parity-close/bots.json](../docs/audit/parity-close/bots.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/parity-close/bots.log](../docs/audit/parity-close/bots.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/parity-close/bots.md](../docs/audit/parity-close/bots.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/parity-close/final.md](../docs/audit/parity-close/final.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/parity-close/full-retry.log](../docs/audit/parity-close/full-retry.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/parity-close/full.log](../docs/audit/parity-close/full.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/parity-close/nonmac-dark.png](../docs/audit/parity-close/nonmac-dark.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/parity-close/nonmac-light.png](../docs/audit/parity-close/nonmac-light.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/parity-close/nonmac.json](../docs/audit/parity-close/nonmac.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/parity-close/nonmac.log](../docs/audit/parity-close/nonmac.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/parity-close/review.md](../docs/audit/parity-close/review.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/pc-migration/MIGRATION.md](../docs/audit/pc-migration/MIGRATION.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/pc-migration/after.json](../docs/audit/pc-migration/after.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/pc-migration/all-references.log.gz](../docs/audit/pc-migration/all-references.log.gz) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/pc-migration/before.json](../docs/audit/pc-migration/before.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/pc-migration/fsck.exit](../docs/audit/pc-migration/fsck.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/pc-migration/fsck.log](../docs/audit/pc-migration/fsck.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/pc-migration/full-final.exit](../docs/audit/pc-migration/full-final.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/pc-migration/full-final.log](../docs/audit/pc-migration/full-final.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/pc-migration/full.exit](../docs/audit/pc-migration/full.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/pc-migration/full.log](../docs/audit/pc-migration/full.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/pc-migration/grep-errors.log.gz](../docs/audit/pc-migration/grep-errors.log.gz) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/pc-migration/grep.exit](../docs/audit/pc-migration/grep.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/pc-migration/min-new.exit](../docs/audit/pc-migration/min-new.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/pc-migration/min-new.log](../docs/audit/pc-migration/min-new.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/pc-migration/min-old.exit](../docs/audit/pc-migration/min-old.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/pc-migration/min-old.log](../docs/audit/pc-migration/min-old.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/pc-migration/push-paths.log](../docs/audit/pc-migration/push-paths.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/pc-migration/references.json](../docs/audit/pc-migration/references.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/pc-migration/remote-default.log](../docs/audit/pc-migration/remote-default.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/pc-migration/remote-https.log](../docs/audit/pc-migration/remote-https.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/pc-migration/remote-paths.log](../docs/audit/pc-migration/remote-paths.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/pc-migration/search-counts.json](../docs/audit/pc-migration/search-counts.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/pc-migration/search.sha256](../docs/audit/pc-migration/search.sha256) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/pc-migration/venv-backup.sha256](../docs/audit/pc-migration/venv-backup.sha256) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/pc-migration/venv-references.json](../docs/audit/pc-migration/venv-references.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/browser-dark-lan.log](../docs/audit/phone-extensions/browser-dark-lan.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/browser-dark-relay.log](../docs/audit/phone-extensions/browser-dark-relay.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/browser-light-lan.log](../docs/audit/phone-extensions/browser-light-lan.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/browser-light-relay.log](../docs/audit/phone-extensions/browser-light-relay.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-ignore/browser-dark-lan.log](../docs/audit/phone-extensions/cards-ignore/browser-dark-lan.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-ignore/browser-dark-relay.log](../docs/audit/phone-extensions/cards-ignore/browser-dark-relay.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-ignore/browser-light-lan.log](../docs/audit/phone-extensions/cards-ignore/browser-light-lan.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-ignore/browser-light-relay.log](../docs/audit/phone-extensions/cards-ignore/browser-light-relay.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-ignore/cards-dark-lan.json](../docs/audit/phone-extensions/cards-ignore/cards-dark-lan.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-ignore/cards-dark-relay.json](../docs/audit/phone-extensions/cards-ignore/cards-dark-relay.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-ignore/cards-light-lan.json](../docs/audit/phone-extensions/cards-ignore/cards-light-lan.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-ignore/cards-light-relay.json](../docs/audit/phone-extensions/cards-ignore/cards-light-relay.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-ignore/phone-browser-dark-lan.png](../docs/audit/phone-extensions/cards-ignore/phone-browser-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-ignore/phone-browser-dark-relay.png](../docs/audit/phone-extensions/cards-ignore/phone-browser-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-ignore/phone-browser-ignore-dark-lan.png](../docs/audit/phone-extensions/cards-ignore/phone-browser-ignore-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-ignore/phone-browser-ignore-dark-relay.png](../docs/audit/phone-extensions/cards-ignore/phone-browser-ignore-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-ignore/phone-browser-ignore-light-lan.png](../docs/audit/phone-extensions/cards-ignore/phone-browser-ignore-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-ignore/phone-browser-ignore-light-relay.png](../docs/audit/phone-extensions/cards-ignore/phone-browser-ignore-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-ignore/phone-browser-light-lan.png](../docs/audit/phone-extensions/cards-ignore/phone-browser-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-ignore/phone-browser-light-relay.png](../docs/audit/phone-extensions/cards-ignore/phone-browser-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-ignore/phone-device-dark-lan.png](../docs/audit/phone-extensions/cards-ignore/phone-device-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-ignore/phone-device-dark-relay.png](../docs/audit/phone-extensions/cards-ignore/phone-device-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-ignore/phone-device-light-lan.png](../docs/audit/phone-extensions/cards-ignore/phone-device-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-ignore/phone-device-light-relay.png](../docs/audit/phone-extensions/cards-ignore/phone-device-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-ignore/phone-qr-dark-lan.png](../docs/audit/phone-extensions/cards-ignore/phone-qr-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-ignore/phone-qr-dark-relay.png](../docs/audit/phone-extensions/cards-ignore/phone-qr-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-ignore/phone-qr-light-lan.png](../docs/audit/phone-extensions/cards-ignore/phone-qr-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-ignore/phone-qr-light-relay.png](../docs/audit/phone-extensions/cards-ignore/phone-qr-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-ignore/phone-readback.json](../docs/audit/phone-extensions/cards-ignore/phone-readback.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-ignore/run.log](../docs/audit/phone-extensions/cards-ignore/run.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-keep/browser-dark-lan.log](../docs/audit/phone-extensions/cards-keep/browser-dark-lan.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-keep/browser-dark-relay.log](../docs/audit/phone-extensions/cards-keep/browser-dark-relay.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-keep/browser-light-lan.log](../docs/audit/phone-extensions/cards-keep/browser-light-lan.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-keep/browser-light-relay.log](../docs/audit/phone-extensions/cards-keep/browser-light-relay.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-keep/cards-dark-lan.json](../docs/audit/phone-extensions/cards-keep/cards-dark-lan.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-keep/cards-dark-relay.json](../docs/audit/phone-extensions/cards-keep/cards-dark-relay.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-keep/cards-light-lan.json](../docs/audit/phone-extensions/cards-keep/cards-light-lan.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-keep/cards-light-relay.json](../docs/audit/phone-extensions/cards-keep/cards-light-relay.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-keep/phone-browser-dark-lan.png](../docs/audit/phone-extensions/cards-keep/phone-browser-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-keep/phone-browser-dark-relay.png](../docs/audit/phone-extensions/cards-keep/phone-browser-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-keep/phone-browser-keep-dark-lan.png](../docs/audit/phone-extensions/cards-keep/phone-browser-keep-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-keep/phone-browser-keep-dark-relay.png](../docs/audit/phone-extensions/cards-keep/phone-browser-keep-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-keep/phone-browser-keep-light-lan.png](../docs/audit/phone-extensions/cards-keep/phone-browser-keep-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-keep/phone-browser-keep-light-relay.png](../docs/audit/phone-extensions/cards-keep/phone-browser-keep-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-keep/phone-browser-light-lan.png](../docs/audit/phone-extensions/cards-keep/phone-browser-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-keep/phone-browser-light-relay.png](../docs/audit/phone-extensions/cards-keep/phone-browser-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-keep/phone-device-dark-lan.png](../docs/audit/phone-extensions/cards-keep/phone-device-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-keep/phone-device-dark-relay.png](../docs/audit/phone-extensions/cards-keep/phone-device-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-keep/phone-device-light-lan.png](../docs/audit/phone-extensions/cards-keep/phone-device-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-keep/phone-device-light-relay.png](../docs/audit/phone-extensions/cards-keep/phone-device-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-keep/phone-qr-dark-lan.png](../docs/audit/phone-extensions/cards-keep/phone-qr-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-keep/phone-qr-dark-relay.png](../docs/audit/phone-extensions/cards-keep/phone-qr-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-keep/phone-qr-light-lan.png](../docs/audit/phone-extensions/cards-keep/phone-qr-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-keep/phone-qr-light-relay.png](../docs/audit/phone-extensions/cards-keep/phone-qr-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-keep/phone-readback.json](../docs/audit/phone-extensions/cards-keep/phone-readback.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards-keep/run.log](../docs/audit/phone-extensions/cards-keep/run.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards.md](../docs/audit/phone-extensions/cards.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/browser-dark-lan.log](../docs/audit/phone-extensions/cards/browser-dark-lan.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/browser-dark-relay.log](../docs/audit/phone-extensions/cards/browser-dark-relay.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/browser-light-lan.log](../docs/audit/phone-extensions/cards/browser-light-lan.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/browser-light-relay.log](../docs/audit/phone-extensions/cards/browser-light-relay.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/cards-dark-lan.json](../docs/audit/phone-extensions/cards/cards-dark-lan.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/cards-dark-relay.json](../docs/audit/phone-extensions/cards/cards-dark-relay.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/cards-light-lan.json](../docs/audit/phone-extensions/cards/cards-light-lan.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/cards-light-relay.json](../docs/audit/phone-extensions/cards/cards-light-relay.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/phone-browser-approve-dark-lan.png](../docs/audit/phone-extensions/cards/phone-browser-approve-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/phone-browser-approve-dark-relay.png](../docs/audit/phone-extensions/cards/phone-browser-approve-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/phone-browser-approve-light-lan.png](../docs/audit/phone-extensions/cards/phone-browser-approve-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/phone-browser-approve-light-relay.png](../docs/audit/phone-extensions/cards/phone-browser-approve-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/phone-browser-approved-dark-lan.png](../docs/audit/phone-extensions/cards/phone-browser-approved-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/phone-browser-approved-dark-relay.png](../docs/audit/phone-extensions/cards/phone-browser-approved-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/phone-browser-approved-light-lan.png](../docs/audit/phone-extensions/cards/phone-browser-approved-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/phone-browser-approved-light-relay.png](../docs/audit/phone-extensions/cards/phone-browser-approved-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/phone-browser-dark-lan.png](../docs/audit/phone-extensions/cards/phone-browser-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/phone-browser-dark-relay.png](../docs/audit/phone-extensions/cards/phone-browser-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/phone-browser-denied-dark-lan.png](../docs/audit/phone-extensions/cards/phone-browser-denied-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/phone-browser-denied-dark-relay.png](../docs/audit/phone-extensions/cards/phone-browser-denied-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/phone-browser-denied-light-lan.png](../docs/audit/phone-extensions/cards/phone-browser-denied-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/phone-browser-denied-light-relay.png](../docs/audit/phone-extensions/cards/phone-browser-denied-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/phone-browser-light-lan.png](../docs/audit/phone-extensions/cards/phone-browser-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/phone-browser-light-relay.png](../docs/audit/phone-extensions/cards/phone-browser-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/phone-browser-skipped-dark-lan.png](../docs/audit/phone-extensions/cards/phone-browser-skipped-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/phone-browser-skipped-dark-relay.png](../docs/audit/phone-extensions/cards/phone-browser-skipped-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/phone-browser-skipped-light-lan.png](../docs/audit/phone-extensions/cards/phone-browser-skipped-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/phone-browser-skipped-light-relay.png](../docs/audit/phone-extensions/cards/phone-browser-skipped-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/phone-device-dark-lan.png](../docs/audit/phone-extensions/cards/phone-device-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/phone-device-dark-relay.png](../docs/audit/phone-extensions/cards/phone-device-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/phone-device-light-lan.png](../docs/audit/phone-extensions/cards/phone-device-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/phone-device-light-relay.png](../docs/audit/phone-extensions/cards/phone-device-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/phone-qr-dark-lan.png](../docs/audit/phone-extensions/cards/phone-qr-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/phone-qr-dark-relay.png](../docs/audit/phone-extensions/cards/phone-qr-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/phone-qr-light-lan.png](../docs/audit/phone-extensions/cards/phone-qr-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/phone-qr-light-relay.png](../docs/audit/phone-extensions/cards/phone-qr-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/phone-readback.json](../docs/audit/phone-extensions/cards/phone-readback.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/cards/run.log](../docs/audit/phone-extensions/cards/run.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/delivery.json](../docs/audit/phone-extensions/delivery.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/delivery.md](../docs/audit/phone-extensions/delivery.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/download.md](../docs/audit/phone-extensions/download.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/download/browser-dark-lan.log](../docs/audit/phone-extensions/download/browser-dark-lan.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/download/browser-dark-relay.log](../docs/audit/phone-extensions/download/browser-dark-relay.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/download/browser-light-lan.log](../docs/audit/phone-extensions/download/browser-light-lan.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/download/browser-light-relay.log](../docs/audit/phone-extensions/download/browser-light-relay.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/download/phone-browser-dark-lan.png](../docs/audit/phone-extensions/download/phone-browser-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/download/phone-browser-dark-relay.png](../docs/audit/phone-extensions/download/phone-browser-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/download/phone-browser-light-lan.png](../docs/audit/phone-extensions/download/phone-browser-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/download/phone-browser-light-relay.png](../docs/audit/phone-extensions/download/phone-browser-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/download/phone-device-dark-lan.png](../docs/audit/phone-extensions/download/phone-device-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/download/phone-device-dark-relay.png](../docs/audit/phone-extensions/download/phone-device-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/download/phone-device-light-lan.png](../docs/audit/phone-extensions/download/phone-device-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/download/phone-device-light-relay.png](../docs/audit/phone-extensions/download/phone-device-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/download/phone-qr-dark-lan.png](../docs/audit/phone-extensions/download/phone-qr-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/download/phone-qr-dark-relay.png](../docs/audit/phone-extensions/download/phone-qr-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/download/phone-qr-light-lan.png](../docs/audit/phone-extensions/download/phone-qr-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/download/phone-qr-light-relay.png](../docs/audit/phone-extensions/download/phone-qr-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/download/phone-readback.json](../docs/audit/phone-extensions/download/phone-readback.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/download/run.log](../docs/audit/phone-extensions/download/run.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/file-chooser-failure.log](../docs/audit/phone-extensions/file-chooser-failure.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/full.log](../docs/audit/phone-extensions/full.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/install.md](../docs/audit/phone-extensions/install.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/install/browser-dark-lan.log](../docs/audit/phone-extensions/install/browser-dark-lan.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/install/browser-dark-relay.log](../docs/audit/phone-extensions/install/browser-dark-relay.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/install/browser-light-lan.log](../docs/audit/phone-extensions/install/browser-light-lan.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/install/browser-light-relay.log](../docs/audit/phone-extensions/install/browser-light-relay.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/install/install-dark-lan.json](../docs/audit/phone-extensions/install/install-dark-lan.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/install/install-dark-relay.json](../docs/audit/phone-extensions/install/install-dark-relay.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/install/install-light-lan.json](../docs/audit/phone-extensions/install/install-light-lan.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/install/install-light-relay.json](../docs/audit/phone-extensions/install/install-light-relay.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/install/phone-browser-dark-lan.png](../docs/audit/phone-extensions/install/phone-browser-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/install/phone-browser-dark-relay.png](../docs/audit/phone-extensions/install/phone-browser-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/install/phone-browser-install-dark-lan.png](../docs/audit/phone-extensions/install/phone-browser-install-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/install/phone-browser-install-dark-relay.png](../docs/audit/phone-extensions/install/phone-browser-install-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/install/phone-browser-install-light-lan.png](../docs/audit/phone-extensions/install/phone-browser-install-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/install/phone-browser-install-light-relay.png](../docs/audit/phone-extensions/install/phone-browser-install-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/install/phone-browser-light-lan.png](../docs/audit/phone-extensions/install/phone-browser-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/install/phone-browser-light-relay.png](../docs/audit/phone-extensions/install/phone-browser-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/install/phone-device-dark-lan.png](../docs/audit/phone-extensions/install/phone-device-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/install/phone-device-dark-relay.png](../docs/audit/phone-extensions/install/phone-device-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/install/phone-device-light-lan.png](../docs/audit/phone-extensions/install/phone-device-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/install/phone-device-light-relay.png](../docs/audit/phone-extensions/install/phone-device-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/install/phone-qr-dark-lan.png](../docs/audit/phone-extensions/install/phone-qr-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/install/phone-qr-dark-relay.png](../docs/audit/phone-extensions/install/phone-qr-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/install/phone-qr-light-lan.png](../docs/audit/phone-extensions/install/phone-qr-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/install/phone-qr-light-relay.png](../docs/audit/phone-extensions/install/phone-qr-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/install/phone-readback.json](../docs/audit/phone-extensions/install/phone-readback.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/install/run.log](../docs/audit/phone-extensions/install/run.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/phone-browser-dark-lan.png](../docs/audit/phone-extensions/phone-browser-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/phone-browser-dark-relay.png](../docs/audit/phone-extensions/phone-browser-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/phone-browser-light-lan.png](../docs/audit/phone-extensions/phone-browser-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/phone-browser-light-relay.png](../docs/audit/phone-extensions/phone-browser-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/phone-device-dark-lan.png](../docs/audit/phone-extensions/phone-device-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/phone-device-dark-relay.png](../docs/audit/phone-extensions/phone-device-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/phone-device-light-lan.png](../docs/audit/phone-extensions/phone-device-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/phone-device-light-relay.png](../docs/audit/phone-extensions/phone-device-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/phone-qr-dark-lan.png](../docs/audit/phone-extensions/phone-qr-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/phone-qr-dark-relay.png](../docs/audit/phone-extensions/phone-qr-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/phone-qr-light-lan.png](../docs/audit/phone-extensions/phone-qr-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/phone-qr-light-relay.png](../docs/audit/phone-extensions/phone-qr-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/phone-readback.json](../docs/audit/phone-extensions/phone-readback.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/pushes.md](../docs/audit/phone-extensions/pushes.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/recovery-audit.json](../docs/audit/phone-extensions/recovery-audit.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/recovery-tests.log](../docs/audit/phone-extensions/recovery-tests.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/recovery.md](../docs/audit/phone-extensions/recovery.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/tasks.md](../docs/audit/phone-extensions/tasks.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/tasks/browser-dark-lan.log](../docs/audit/phone-extensions/tasks/browser-dark-lan.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/tasks/browser-dark-relay.log](../docs/audit/phone-extensions/tasks/browser-dark-relay.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/tasks/browser-light-lan.log](../docs/audit/phone-extensions/tasks/browser-light-lan.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/tasks/browser-light-relay.log](../docs/audit/phone-extensions/tasks/browser-light-relay.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/tasks/phone-browser-dark-lan.png](../docs/audit/phone-extensions/tasks/phone-browser-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/tasks/phone-browser-dark-relay.png](../docs/audit/phone-extensions/tasks/phone-browser-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/tasks/phone-browser-light-lan.png](../docs/audit/phone-extensions/tasks/phone-browser-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/tasks/phone-browser-light-relay.png](../docs/audit/phone-extensions/tasks/phone-browser-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/tasks/phone-browser-tasks-dark-lan.png](../docs/audit/phone-extensions/tasks/phone-browser-tasks-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/tasks/phone-browser-tasks-dark-relay.png](../docs/audit/phone-extensions/tasks/phone-browser-tasks-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/tasks/phone-browser-tasks-light-lan.png](../docs/audit/phone-extensions/tasks/phone-browser-tasks-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/tasks/phone-browser-tasks-light-relay.png](../docs/audit/phone-extensions/tasks/phone-browser-tasks-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/tasks/phone-device-dark-lan.png](../docs/audit/phone-extensions/tasks/phone-device-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/tasks/phone-device-dark-relay.png](../docs/audit/phone-extensions/tasks/phone-device-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/tasks/phone-device-light-lan.png](../docs/audit/phone-extensions/tasks/phone-device-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/tasks/phone-device-light-relay.png](../docs/audit/phone-extensions/tasks/phone-device-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/tasks/phone-qr-dark-lan.png](../docs/audit/phone-extensions/tasks/phone-qr-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/tasks/phone-qr-dark-relay.png](../docs/audit/phone-extensions/tasks/phone-qr-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/tasks/phone-qr-light-lan.png](../docs/audit/phone-extensions/tasks/phone-qr-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/tasks/phone-qr-light-relay.png](../docs/audit/phone-extensions/tasks/phone-qr-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/tasks/phone-readback.json](../docs/audit/phone-extensions/tasks/phone-readback.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/tasks/run.log](../docs/audit/phone-extensions/tasks/run.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/tasks/tasks-dark-lan.json](../docs/audit/phone-extensions/tasks/tasks-dark-lan.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/tasks/tasks-dark-relay.json](../docs/audit/phone-extensions/tasks/tasks-dark-relay.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/tasks/tasks-light-lan.json](../docs/audit/phone-extensions/tasks/tasks-light-lan.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/tasks/tasks-light-relay.json](../docs/audit/phone-extensions/tasks/tasks-light-relay.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/upload-ui.log](../docs/audit/phone-extensions/upload-ui.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/phone-extensions/upload.md](../docs/audit/phone-extensions/upload.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qml-shell-audit.md](../docs/audit/qml-shell-audit.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/abi.md](../docs/audit/qt611/abi.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/application-baseline.log](../docs/audit/qt611/application-baseline.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/application-diff.log](../docs/audit/qt611/application-diff.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/application-final.log](../docs/audit/qt611/application-final.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/build-environment.log](../docs/audit/qt611/build-environment.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/build.md](../docs/audit/qt611/build.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/closeout.md](../docs/audit/qt611/closeout.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/configure-final.exit](../docs/audit/qt611/configure-final.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/configure-final.log](../docs/audit/qt611/configure-final.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/configure-make.log](../docs/audit/qt611/configure-make.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/configure.exit](../docs/audit/qt611/configure.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/configure.log](../docs/audit/qt611/configure.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/dark-commit.png](../docs/audit/qt611/dark-commit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/dark-maps.log](../docs/audit/qt611/dark-maps.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/dark-preedit.png](../docs/audit/qt611/dark-preedit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/dark-readback.json](../docs/audit/qt611/dark-readback.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/dark-roundtrip.png](../docs/audit/qt611/dark-roundtrip.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/dark-session.json](../docs/audit/qt611/dark-session.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/evidence-manifest.json](../docs/audit/qt611/evidence-manifest.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/fcitx-build.exit](../docs/audit/qt611/fcitx-build.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/fcitx-build.log](../docs/audit/qt611/fcitx-build.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/fcitx-configure.exit](../docs/audit/qt611/fcitx-configure.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/fcitx-configure.log](../docs/audit/qt611/fcitx-configure.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/fcitx-dark.log](../docs/audit/qt611/fcitx-dark.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/fcitx-install.exit](../docs/audit/qt611/fcitx-install.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/fcitx-install.log](../docs/audit/qt611/fcitx-install.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/fcitx-light.log](../docs/audit/qt611/fcitx-light.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/fcitx-link-command.log](../docs/audit/qt611/fcitx-link-command.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/first-light-timing/README.md](../docs/audit/qt611/first-light-timing/README.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/first-light-timing/fcitx-light.log](../docs/audit/qt611/first-light-timing/fcitx-light.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/first-light-timing/ime-light-dbus.log](../docs/audit/qt611/first-light-timing/ime-light-dbus.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/first-light-timing/light-commit.png](../docs/audit/qt611/first-light-timing/light-commit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/first-light-timing/light-maps.log](../docs/audit/qt611/first-light-timing/light-maps.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/first-light-timing/light-preedit.png](../docs/audit/qt611/first-light-timing/light-preedit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/first-light-timing/light-readback.json](../docs/audit/qt611/first-light-timing/light-readback.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/first-light-timing/light-roundtrip.png](../docs/audit/qt611/first-light-timing/light-roundtrip.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/first-light-timing/light-session.json](../docs/audit/qt611/first-light-timing/light-session.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/first-light-timing/qml-light.exit](../docs/audit/qt611/first-light-timing/qml-light.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/first-light-timing/qml-light.log](../docs/audit/qt611/first-light-timing/qml-light.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/full.exit](../docs/audit/qt611/full.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/full.log](../docs/audit/qt611/full.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/http-request-35759.json](../docs/audit/qt611/http-request-35759.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/http-request-42209.json](../docs/audit/qt611/http-request-42209.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/http-request-45671.json](../docs/audit/qt611/http-request-45671.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/ime-dark-dbus.log](../docs/audit/qt611/ime-dark-dbus.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/ime-light-dbus.log](../docs/audit/qt611/ime-light-dbus.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/independent-readback.json](../docs/audit/qt611/independent-readback.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/input.md](../docs/audit/qt611/input.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/inputs.sha256](../docs/audit/qt611/inputs.sha256) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/light-commit.png](../docs/audit/qt611/light-commit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/light-maps.log](../docs/audit/qt611/light-maps.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/light-preedit.png](../docs/audit/qt611/light-preedit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/light-readback.json](../docs/audit/qt611/light-readback.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/light-roundtrip.png](../docs/audit/qt611/light-roundtrip.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/light-session.json](../docs/audit/qt611/light-session.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/load-error.log](../docs/audit/qt611/load-error.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/new-plugin-dynamic.log](../docs/audit/qt611/new-plugin-dynamic.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/new-plugin-ldd.log](../docs/audit/qt611/new-plugin-ldd.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/new-plugin-loader-without-library-path.log](../docs/audit/qt611/new-plugin-loader-without-library-path.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/new-plugin-loader.log](../docs/audit/qt611/new-plugin-loader.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/plugin-loader.log](../docs/audit/qt611/plugin-loader.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/plugin.sha256](../docs/audit/qt611/plugin.sha256) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/push-abi.log](../docs/audit/qt611/push-abi.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/push-build.log](../docs/audit/qt611/push-build.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/push-input.log](../docs/audit/qt611/push-input.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/qml-dark.exit](../docs/audit/qt611/qml-dark.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/qml-dark.log](../docs/audit/qt611/qml-dark.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/qml-light.exit](../docs/audit/qt611/qml-light.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/qml-light.log](../docs/audit/qt611/qml-light.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/remote-abi.log](../docs/audit/qt611/remote-abi.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/remote-build.log](../docs/audit/qt611/remote-build.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/remote-input.log](../docs/audit/qt611/remote-input.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/runtime-gui-services.log](../docs/audit/qt611/runtime-gui-services.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/runtime-symbols.log](../docs/audit/qt611/runtime-symbols.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/sdk-build.exit](../docs/audit/qt611/sdk-build.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/sdk-build.log](../docs/audit/qt611/sdk-build.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/sdk-config.summary](../docs/audit/qt611/sdk-config.summary) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/sdk-install.exit](../docs/audit/qt611/sdk-install.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/sdk-install.log](../docs/audit/qt611/sdk-install.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/sdk-qmake.log](../docs/audit/qt611/sdk-qmake.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/sdk-targets.log](../docs/audit/qt611/sdk-targets.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/source-integrity.json](../docs/audit/qt611/source-integrity.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/system-dynamic.log](../docs/audit/qt611/system-dynamic.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/system-gui-symbol.log](../docs/audit/qt611/system-gui-symbol.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/system-ldd.log](../docs/audit/qt611/system-ldd.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/system-packages.log](../docs/audit/qt611/system-packages.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/system-symbols.log](../docs/audit/qt611/system-symbols.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/versions.log](../docs/audit/qt611/versions.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/qt611/wayland-symbol.log](../docs/audit/qt611/wayland-symbol.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/REPORT.md](../docs/audit/raster-backend/REPORT.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/blur-differences.json](../docs/audit/raster-backend/blur-differences.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/blur-profile.json](../docs/audit/raster-backend/blur-profile.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/blur.log](../docs/audit/raster-backend/blur.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/dark-fixture.json](../docs/audit/raster-backend/dark-fixture.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/dark-list-geometry.json](../docs/audit/raster-backend/dark-list-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/dark-list.png](../docs/audit/raster-backend/dark-list.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/dark-mcp-bottom-geometry.json](../docs/audit/raster-backend/dark-mcp-bottom-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/dark-mcp-bottom.png](../docs/audit/raster-backend/dark-mcp-bottom.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/dark-mcp-detail-geometry.json](../docs/audit/raster-backend/dark-mcp-detail-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/dark-mcp-detail.png](../docs/audit/raster-backend/dark-mcp-detail.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/dark-raster-0-geometry.json](../docs/audit/raster-backend/dark-raster-0-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/dark-raster-0.png](../docs/audit/raster-backend/dark-raster-0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/dark-raster-1-geometry.json](../docs/audit/raster-backend/dark-raster-1-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/dark-raster-1.png](../docs/audit/raster-backend/dark-raster-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/dark-shadow-color-blur-0.2.png](../docs/audit/raster-backend/dark-shadow-color-blur-0.2.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/dark-shadow-color-blur-0.8.png](../docs/audit/raster-backend/dark-shadow-color-blur-0.8.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/dark-shadow-color-blur-0.png](../docs/audit/raster-backend/dark-shadow-color-blur-0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/dark-shadow-color-blur-1.png](../docs/audit/raster-backend/dark-shadow-color-blur-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/dark-skill-detail-geometry.json](../docs/audit/raster-backend/dark-skill-detail-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/dark-skill-detail.png](../docs/audit/raster-backend/dark-skill-detail.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/dark-state-check-geometry.json](../docs/audit/raster-backend/dark-state-check-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/dark-state-check.png](../docs/audit/raster-backend/dark-state-check.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/dark.log](../docs/audit/raster-backend/dark.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/font-results.json](../docs/audit/raster-backend/font-results.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/light-fixture.json](../docs/audit/raster-backend/light-fixture.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/light-list-geometry.json](../docs/audit/raster-backend/light-list-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/light-list.png](../docs/audit/raster-backend/light-list.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/light-mcp-bottom-geometry.json](../docs/audit/raster-backend/light-mcp-bottom-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/light-mcp-bottom.png](../docs/audit/raster-backend/light-mcp-bottom.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/light-mcp-detail-geometry.json](../docs/audit/raster-backend/light-mcp-detail-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/light-mcp-detail.png](../docs/audit/raster-backend/light-mcp-detail.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/light-raster-0-geometry.json](../docs/audit/raster-backend/light-raster-0-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/light-raster-0.png](../docs/audit/raster-backend/light-raster-0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/light-raster-1-geometry.json](../docs/audit/raster-backend/light-raster-1-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/light-raster-1.png](../docs/audit/raster-backend/light-raster-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/light-shadow-color-blur-0.2.png](../docs/audit/raster-backend/light-shadow-color-blur-0.2.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/light-shadow-color-blur-0.8.png](../docs/audit/raster-backend/light-shadow-color-blur-0.8.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/light-shadow-color-blur-0.png](../docs/audit/raster-backend/light-shadow-color-blur-0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/light-shadow-color-blur-1.png](../docs/audit/raster-backend/light-shadow-color-blur-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/light-skill-detail-geometry.json](../docs/audit/raster-backend/light-skill-detail-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/light-skill-detail.png](../docs/audit/raster-backend/light-skill-detail.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/light-state-check-geometry.json](../docs/audit/raster-backend/light-state-check-geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/light-state-check.png](../docs/audit/raster-backend/light-state-check.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/raster-backend/light.log](../docs/audit/raster-backend/light.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/application-diff.log](../docs/audit/remaining-boundaries/application-diff.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/closeout.md](../docs/audit/remaining-boundaries/closeout.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/core-gdb.log](../docs/audit/remaining-boundaries/core-gdb.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/crash-1.exit](../docs/audit/remaining-boundaries/crash-1.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/crash-1.log](../docs/audit/remaining-boundaries/crash-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/crash-2.exit](../docs/audit/remaining-boundaries/crash-2.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/crash-2.log](../docs/audit/remaining-boundaries/crash-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/crash-3.exit](../docs/audit/remaining-boundaries/crash-3.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/crash-3.log](../docs/audit/remaining-boundaries/crash-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/crash-4.exit](../docs/audit/remaining-boundaries/crash-4.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/crash-4.log](../docs/audit/remaining-boundaries/crash-4.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/crash-5.exit](../docs/audit/remaining-boundaries/crash-5.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/crash-5.log](../docs/audit/remaining-boundaries/crash-5.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/crash.md](../docs/audit/remaining-boundaries/crash.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/dark-matrix-0.5.png](../docs/audit/remaining-boundaries/dark-matrix-0.5.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/dark-matrix-0.png](../docs/audit/remaining-boundaries/dark-matrix-0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/full.exit](../docs/audit/remaining-boundaries/full.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/full.log](../docs/audit/remaining-boundaries/full.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/historical-core.sha256](../docs/audit/remaining-boundaries/historical-core.sha256) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/light-matrix-0.5.png](../docs/audit/remaining-boundaries/light-matrix-0.5.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/light-matrix-0.png](../docs/audit/remaining-boundaries/light-matrix-0.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/nested-dbus.log](../docs/audit/remaining-boundaries/nested-dbus.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/nested-fcitx.log](../docs/audit/remaining-boundaries/nested-fcitx.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/nested-session-second.log](../docs/audit/remaining-boundaries/nested-session-second.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/nested-session.log](../docs/audit/remaining-boundaries/nested-session.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/nested-xvfb.log](../docs/audit/remaining-boundaries/nested-xvfb.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/nested/dark-commit.png](../docs/audit/remaining-boundaries/nested/dark-commit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/nested/dark-maps.log](../docs/audit/remaining-boundaries/nested/dark-maps.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/nested/dark-preedit.png](../docs/audit/remaining-boundaries/nested/dark-preedit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/nested/dark-readback.json](../docs/audit/remaining-boundaries/nested/dark-readback.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/nested/dark-roundtrip.png](../docs/audit/remaining-boundaries/nested/dark-roundtrip.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/nested/dark-session.json](../docs/audit/remaining-boundaries/nested/dark-session.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/nested/dark.exit](../docs/audit/remaining-boundaries/nested/dark.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/nested/dark.log](../docs/audit/remaining-boundaries/nested/dark.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/nested/http-request-39543.json](../docs/audit/remaining-boundaries/nested/http-request-39543.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/nested/http-request-42369.json](../docs/audit/remaining-boundaries/nested/http-request-42369.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/nested/light-commit.png](../docs/audit/remaining-boundaries/nested/light-commit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/nested/light-maps.log](../docs/audit/remaining-boundaries/nested/light-maps.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/nested/light-preedit.png](../docs/audit/remaining-boundaries/nested/light-preedit.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/nested/light-readback.json](../docs/audit/remaining-boundaries/nested/light-readback.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/nested/light-roundtrip.png](../docs/audit/remaining-boundaries/nested/light-roundtrip.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/nested/light-session.json](../docs/audit/remaining-boundaries/nested/light-session.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/nested/light.exit](../docs/audit/remaining-boundaries/nested/light.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/nested/light.log](../docs/audit/remaining-boundaries/nested/light.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/phase-matrix.json](../docs/audit/remaining-boundaries/phase-matrix.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/phase-missing-pillow.log](../docs/audit/remaining-boundaries/phase-missing-pillow.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/phase.exit](../docs/audit/remaining-boundaries/phase.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/phase.log](../docs/audit/remaining-boundaries/phase.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/push-crash.log](../docs/audit/remaining-boundaries/push-crash.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/push-pixel.log](../docs/audit/remaining-boundaries/push-pixel.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/push-wayland.log](../docs/audit/remaining-boundaries/push-wayland.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/receiver-instructions.log](../docs/audit/remaining-boundaries/receiver-instructions.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/receiver.log](../docs/audit/remaining-boundaries/receiver.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/repeat-results.json](../docs/audit/remaining-boundaries/repeat-results.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/reverse.exit](../docs/audit/remaining-boundaries/reverse.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/reverse.log](../docs/audit/remaining-boundaries/reverse.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/wayland-dark.exit](../docs/audit/remaining-boundaries/wayland-dark.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/wayland-dark.log](../docs/audit/remaining-boundaries/wayland-dark.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/wayland-dark.png](../docs/audit/remaining-boundaries/wayland-dark.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/wayland-dbus.log](../docs/audit/remaining-boundaries/wayland-dbus.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/wayland-fcitx.log](../docs/audit/remaining-boundaries/wayland-fcitx.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/wayland-independent.json](../docs/audit/remaining-boundaries/wayland-independent.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/wayland-light.exit](../docs/audit/remaining-boundaries/wayland-light.exit) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/wayland-light.log](../docs/audit/remaining-boundaries/wayland-light.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/wayland-light.png](../docs/audit/remaining-boundaries/wayland-light.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/wayland-session.log](../docs/audit/remaining-boundaries/wayland-session.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/wayland.md](../docs/audit/remaining-boundaries/wayland.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/weston-download.log](../docs/audit/remaining-boundaries/weston-download.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/weston-nested.log](../docs/audit/remaining-boundaries/weston-nested.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/weston-second.log](../docs/audit/remaining-boundaries/weston-second.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/weston-version.log](../docs/audit/remaining-boundaries/weston-version.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-boundaries/weston.log](../docs/audit/remaining-boundaries/weston.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-impl/external-capsules.diff](../docs/audit/remaining-impl/external-capsules.diff) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-impl/external-sessions.diff](../docs/audit/remaining-impl/external-sessions.diff) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-impl/external-writes.diff](../docs/audit/remaining-impl/external-writes.diff) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-impl/final-regression.json](../docs/audit/remaining-impl/final-regression.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-impl/first-failure.log](../docs/audit/remaining-impl/first-failure.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-impl/full.log](../docs/audit/remaining-impl/full.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-impl/isolated-final.log](../docs/audit/remaining-impl/isolated-final.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-impl/isolated-full.log](../docs/audit/remaining-impl/isolated-full.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-impl/pytest-final.log](../docs/audit/remaining-impl/pytest-final.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-impl/result.md](../docs/audit/remaining-impl/result.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-impl/rewind-ui.log](../docs/audit/remaining-impl/rewind-ui.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-impl/rewind.md](../docs/audit/remaining-impl/rewind.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-impl/source-manifest.json](../docs/audit/remaining-impl/source-manifest.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-impl/targeted.log](../docs/audit/remaining-impl/targeted.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-impl/verified-final.log](../docs/audit/remaining-impl/verified-final.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-seven/ime-plugin.log](../docs/audit/remaining-seven/ime-plugin.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-seven/notification-probe.log](../docs/audit/remaining-seven/notification-probe.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-seven/notification-success.log](../docs/audit/remaining-seven/notification-success.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-seven/telegram-roundtrip.log](../docs/audit/remaining-seven/telegram-roundtrip.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-three/README.md](../docs/audit/remaining-three/README.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-three/assets/browser-dark.png](../docs/audit/remaining-three/assets/browser-dark.png) | 产品运行资源，随发行包复制并验证 | 随对应职责变更维护 |
| [docs/audit/remaining-three/assets/browser-light.png](../docs/audit/remaining-three/assets/browser-light.png) | 产品运行资源，随发行包复制并验证 | 随对应职责变更维护 |
| [docs/audit/remaining-three/assets/browser-subscribe-dark.png](../docs/audit/remaining-three/assets/browser-subscribe-dark.png) | 产品运行资源，随发行包复制并验证 | 随对应职责变更维护 |
| [docs/audit/remaining-three/assets/browser-subscribe-light.png](../docs/audit/remaining-three/assets/browser-subscribe-light.png) | 产品运行资源，随发行包复制并验证 | 随对应职责变更维护 |
| [docs/audit/remaining-three/assets/feishu-config.json](../docs/audit/remaining-three/assets/feishu-config.json) | 产品运行资源，随发行包复制并验证 | 随对应职责变更维护 |
| [docs/audit/remaining-three/assets/feishu-error-dark.png](../docs/audit/remaining-three/assets/feishu-error-dark.png) | 产品运行资源，随发行包复制并验证 | 随对应职责变更维护 |
| [docs/audit/remaining-three/assets/feishu-error-light.png](../docs/audit/remaining-three/assets/feishu-error-light.png) | 产品运行资源，随发行包复制并验证 | 随对应职责变更维护 |
| [docs/audit/remaining-three/assets/feishu-pair-dark.png](../docs/audit/remaining-three/assets/feishu-pair-dark.png) | 产品运行资源，随发行包复制并验证 | 随对应职责变更维护 |
| [docs/audit/remaining-three/assets/feishu-pair-light.png](../docs/audit/remaining-three/assets/feishu-pair-light.png) | 产品运行资源，随发行包复制并验证 | 随对应职责变更维护 |
| [docs/audit/remaining-three/assets/task-answer-dark.png](../docs/audit/remaining-three/assets/task-answer-dark.png) | 产品运行资源，随发行包复制并验证 | 随对应职责变更维护 |
| [docs/audit/remaining-three/assets/task-answer-light.png](../docs/audit/remaining-three/assets/task-answer-light.png) | 产品运行资源，随发行包复制并验证 | 随对应职责变更维护 |
| [docs/audit/remaining-three/assets/task-fallback.json](../docs/audit/remaining-three/assets/task-fallback.json) | 产品运行资源，随发行包复制并验证 | 随对应职责变更维护 |
| [docs/audit/remaining-three/assets/task-stop-dark.png](../docs/audit/remaining-three/assets/task-stop-dark.png) | 产品运行资源，随发行包复制并验证 | 随对应职责变更维护 |
| [docs/audit/remaining-three/assets/task-stop-light.png](../docs/audit/remaining-three/assets/task-stop-light.png) | 产品运行资源，随发行包复制并验证 | 随对应职责变更维护 |
| [docs/audit/remaining-three/assets/web-entry-dark.png](../docs/audit/remaining-three/assets/web-entry-dark.png) | 产品运行资源，随发行包复制并验证 | 随对应职责变更维护 |
| [docs/audit/remaining-three/assets/web-entry-light.png](../docs/audit/remaining-three/assets/web-entry-light.png) | 产品运行资源，随发行包复制并验证 | 随对应职责变更维护 |
| [docs/audit/remaining-three/assets/web-pair.json](../docs/audit/remaining-three/assets/web-pair.json) | 产品运行资源，随发行包复制并验证 | 随对应职责变更维护 |
| [docs/audit/remaining-three/assets/web-paired-dark.png](../docs/audit/remaining-three/assets/web-paired-dark.png) | 产品运行资源，随发行包复制并验证 | 随对应职责变更维护 |
| [docs/audit/remaining-three/assets/web-paired-light.png](../docs/audit/remaining-three/assets/web-paired-light.png) | 产品运行资源，随发行包复制并验证 | 随对应职责变更维护 |
| [docs/audit/remaining-three/baseline.txt](../docs/audit/remaining-three/baseline.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-three/browser-host.log](../docs/audit/remaining-three/browser-host.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-three/browser.json](../docs/audit/remaining-three/browser.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-three/browser.log](../docs/audit/remaining-three/browser.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-three/checklist.md](../docs/audit/remaining-three/checklist.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-three/evidence-manifest.json](../docs/audit/remaining-three/evidence-manifest.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-three/external-changes.json](../docs/audit/remaining-three/external-changes.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-three/external-working-tree.patch](../docs/audit/remaining-three/external-working-tree.patch) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-three/feishu.log](../docs/audit/remaining-three/feishu.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-three/feishu.md](../docs/audit/remaining-three/feishu.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-three/final.md](../docs/audit/remaining-three/final.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-three/focused.log](../docs/audit/remaining-three/focused.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-three/full-final.log](../docs/audit/remaining-three/full-final.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-three/full.log](../docs/audit/remaining-three/full.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-three/publish.md](../docs/audit/remaining-three/publish.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-three/push-feishu-verify.log](../docs/audit/remaining-three/push-feishu-verify.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-three/push-feishu.log](../docs/audit/remaining-three/push-feishu.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-three/push-task-verify.log](../docs/audit/remaining-three/push-task-verify.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-three/push-task.log](../docs/audit/remaining-three/push-task.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-three/push-web.log](../docs/audit/remaining-three/push-web.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-three/regression-snapshot.json](../docs/audit/remaining-three/regression-snapshot.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-three/task-focused.log](../docs/audit/remaining-three/task-focused.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-three/task.log](../docs/audit/remaining-three/task.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-three/task.md](../docs/audit/remaining-three/task.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-three/unit.log](../docs/audit/remaining-three/unit.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-three/web.log](../docs/audit/remaining-three/web.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining-three/web.md](../docs/audit/remaining-three/web.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining/implementation-boundaries.md](../docs/audit/remaining/implementation-boundaries.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining/import-after.log](../docs/audit/remaining/import-after.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining/import-before.log](../docs/audit/remaining/import-before.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining/import-fix.md](../docs/audit/remaining/import-fix.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining/import-runtime.log](../docs/audit/remaining/import-runtime.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining/pytest-full.log](../docs/audit/remaining/pytest-full.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remaining/result.md](../docs/audit/remaining/result.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/F62.md](../docs/audit/remote-qr-phone/F62.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/F64.md](../docs/audit/remote-qr-phone/F64.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/browser-dark-lan.log](../docs/audit/remote-qr-phone/browser-dark-lan.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/browser-dark-relay.log](../docs/audit/remote-qr-phone/browser-dark-relay.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/browser-light-lan.log](../docs/audit/remote-qr-phone/browser-light-lan.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/browser-light-relay.log](../docs/audit/remote-qr-phone/browser-light-relay.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/compat-after.log](../docs/audit/remote-qr-phone/compat-after.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/compat-before.log](../docs/audit/remote-qr-phone/compat-before.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/delivery.md](../docs/audit/remote-qr-phone/delivery.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/feishu-owner-dark.png](../docs/audit/remote-qr-phone/feishu-owner-dark.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/feishu-owner-light.png](../docs/audit/remote-qr-phone/feishu-owner-light.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/feishu-qr-dark.png](../docs/audit/remote-qr-phone/feishu-qr-dark.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/feishu-qr-light.png](../docs/audit/remote-qr-phone/feishu-qr-light.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/feishu-readback.json](../docs/audit/remote-qr-phone/feishu-readback.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/feishu-real-registration.log](../docs/audit/remote-qr-phone/feishu-real-registration.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/feishu-ui.log](../docs/audit/remote-qr-phone/feishu-ui.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/full-regression-retry.log](../docs/audit/remote-qr-phone/full-regression-retry.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/full-regression.log](../docs/audit/remote-qr-phone/full-regression.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/links-isolated.log](../docs/audit/remote-qr-phone/links-isolated.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/phone-browser-dark-lan.png](../docs/audit/remote-qr-phone/phone-browser-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/phone-browser-dark-relay.png](../docs/audit/remote-qr-phone/phone-browser-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/phone-browser-light-lan.png](../docs/audit/remote-qr-phone/phone-browser-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/phone-browser-light-relay.png](../docs/audit/remote-qr-phone/phone-browser-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/phone-device-dark-lan.png](../docs/audit/remote-qr-phone/phone-device-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/phone-device-dark-relay.png](../docs/audit/remote-qr-phone/phone-device-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/phone-device-light-lan.png](../docs/audit/remote-qr-phone/phone-device-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/phone-device-light-relay.png](../docs/audit/remote-qr-phone/phone-device-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/phone-qr-dark-lan.png](../docs/audit/remote-qr-phone/phone-qr-dark-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/phone-qr-dark-relay.png](../docs/audit/remote-qr-phone/phone-qr-dark-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/phone-qr-light-lan.png](../docs/audit/remote-qr-phone/phone-qr-light-lan.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/phone-qr-light-relay.png](../docs/audit/remote-qr-phone/phone-qr-light-relay.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/phone-readback.json](../docs/audit/remote-qr-phone/phone-readback.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/phone-ui.log](../docs/audit/remote-qr-phone/phone-ui.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/remote-qr-phone/qr-compat-check.log](../docs/audit/remote-qr-phone/qr-compat-check.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/REPORT.md](../docs/audit/session-switch/REPORT.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/DATA.md](../docs/audit/session-switch/architecture/DATA.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/REPORT.md](../docs/audit/session-switch/architecture/REPORT.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/baseline-1-cold.png](../docs/audit/session-switch/architecture/baseline-1-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/baseline-1.json](../docs/audit/session-switch/architecture/baseline-1.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/baseline-1.log](../docs/audit/session-switch/architecture/baseline-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/baseline-1.png](../docs/audit/session-switch/architecture/baseline-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/baseline-2-cold.png](../docs/audit/session-switch/architecture/baseline-2-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/baseline-2.json](../docs/audit/session-switch/architecture/baseline-2.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/baseline-2.log](../docs/audit/session-switch/architecture/baseline-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/baseline-2.png](../docs/audit/session-switch/architecture/baseline-2.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/baseline-3-cold.png](../docs/audit/session-switch/architecture/baseline-3-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/baseline-3.json](../docs/audit/session-switch/architecture/baseline-3.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/baseline-3.log](../docs/audit/session-switch/architecture/baseline-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/baseline-3.png](../docs/audit/session-switch/architecture/baseline-3.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/baseline-exits.json](../docs/audit/session-switch/architecture/baseline-exits.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/baseline-runs.log](../docs/audit/session-switch/architecture/baseline-runs.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/baseline-summary.json](../docs/audit/session-switch/architecture/baseline-summary.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/baseline-summary.log](../docs/audit/session-switch/architecture/baseline-summary.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/candidate-test-exits.json](../docs/audit/session-switch/architecture/candidate-test-exits.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/checks.json](../docs/audit/session-switch/architecture/checks.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/commit-1-cold.png](../docs/audit/session-switch/architecture/commit-1-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/commit-1.json](../docs/audit/session-switch/architecture/commit-1.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/commit-1.log](../docs/audit/session-switch/architecture/commit-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/commit-1.png](../docs/audit/session-switch/architecture/commit-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/commit-2-cold.png](../docs/audit/session-switch/architecture/commit-2-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/commit-2.json](../docs/audit/session-switch/architecture/commit-2.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/commit-2.log](../docs/audit/session-switch/architecture/commit-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/commit-2.png](../docs/audit/session-switch/architecture/commit-2.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/commit-3-cold.png](../docs/audit/session-switch/architecture/commit-3-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/commit-3.json](../docs/audit/session-switch/architecture/commit-3.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/commit-3.log](../docs/audit/session-switch/architecture/commit-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/commit-3.png](../docs/audit/session-switch/architecture/commit-3.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/commit-exits.json](../docs/audit/session-switch/architecture/commit-exits.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/commit-runs.log](../docs/audit/session-switch/architecture/commit-runs.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/commit-summary.json](../docs/audit/session-switch/architecture/commit-summary.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/commit-summary.log](../docs/audit/session-switch/architecture/commit-summary.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/commit.patch](../docs/audit/session-switch/architecture/commit.patch) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/grid-1-cold.png](../docs/audit/session-switch/architecture/grid-1-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/grid-1.json](../docs/audit/session-switch/architecture/grid-1.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/grid-1.log](../docs/audit/session-switch/architecture/grid-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/grid-1.png](../docs/audit/session-switch/architecture/grid-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/grid-2-cold.png](../docs/audit/session-switch/architecture/grid-2-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/grid-2.json](../docs/audit/session-switch/architecture/grid-2.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/grid-2.log](../docs/audit/session-switch/architecture/grid-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/grid-2.png](../docs/audit/session-switch/architecture/grid-2.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/grid-3-cold.png](../docs/audit/session-switch/architecture/grid-3-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/grid-3.json](../docs/audit/session-switch/architecture/grid-3.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/grid-3.log](../docs/audit/session-switch/architecture/grid-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/grid-3.png](../docs/audit/session-switch/architecture/grid-3.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/grid-exits.json](../docs/audit/session-switch/architecture/grid-exits.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/grid-runs.log](../docs/audit/session-switch/architecture/grid-runs.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/grid-summary.json](../docs/audit/session-switch/architecture/grid-summary.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/grid-summary.log](../docs/audit/session-switch/architecture/grid-summary.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/grid.patch](../docs/audit/session-switch/architecture/grid.patch) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/layout-1-cold.png](../docs/audit/session-switch/architecture/layout-1-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/layout-1.json](../docs/audit/session-switch/architecture/layout-1.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/layout-1.log](../docs/audit/session-switch/architecture/layout-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/layout-1.png](../docs/audit/session-switch/architecture/layout-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/layout-2-cold.png](../docs/audit/session-switch/architecture/layout-2-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/layout-2.json](../docs/audit/session-switch/architecture/layout-2.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/layout-2.log](../docs/audit/session-switch/architecture/layout-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/layout-2.png](../docs/audit/session-switch/architecture/layout-2.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/layout-3-cold.png](../docs/audit/session-switch/architecture/layout-3-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/layout-3.json](../docs/audit/session-switch/architecture/layout-3.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/layout-3.log](../docs/audit/session-switch/architecture/layout-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/layout-3.png](../docs/audit/session-switch/architecture/layout-3.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/layout-exits.json](../docs/audit/session-switch/architecture/layout-exits.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/layout-runs.log](../docs/audit/session-switch/architecture/layout-runs.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/layout-summary.json](../docs/audit/session-switch/architecture/layout-summary.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/layout-summary.log](../docs/audit/session-switch/architecture/layout-summary.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/layout.patch](../docs/audit/session-switch/architecture/layout.patch) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/measure.py](../docs/audit/session-switch/architecture/measure.py) | 代码模块 measure | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/pytest-candidate-failed.log](../docs/audit/session-switch/architecture/pytest-candidate-failed.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/pytest-full.log](../docs/audit/session-switch/architecture/pytest-full.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/pytest-related.log](../docs/audit/session-switch/architecture/pytest-related.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/run.py](../docs/audit/session-switch/architecture/run.py) | 代码模块 run | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/summary.py](../docs/audit/session-switch/architecture/summary.py) | 代码模块 summary | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/test-exits.json](../docs/audit/session-switch/architecture/test-exits.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/tests.log](../docs/audit/session-switch/architecture/tests.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/architecture/tests.py](../docs/audit/session-switch/architecture/tests.py) | 代码模块 tests | 随对应职责变更维护 |
| [docs/audit/session-switch/baseline-list-test.log](../docs/audit/session-switch/baseline-list-test.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/before-1.json](../docs/audit/session-switch/before-1.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/before-1.log](../docs/audit/session-switch/before-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/before-2.json](../docs/audit/session-switch/before-2.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/before-2.log](../docs/audit/session-switch/before-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/before-3.json](../docs/audit/session-switch/before-3.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/before-3.log](../docs/audit/session-switch/before-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/before.png](../docs/audit/session-switch/before.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/DECISIONS.md](../docs/audit/session-switch/cache/DECISIONS.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/FINAL-EXITS.json](../docs/audit/session-switch/cache/FINAL-EXITS.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/REPRODUCE.md](../docs/audit/session-switch/cache/REPRODUCE.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/RESULTS.md](../docs/audit/session-switch/cache/RESULTS.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/accepted-after-1-cold.png](../docs/audit/session-switch/cache/accepted-after-1-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/accepted-after-1.json](../docs/audit/session-switch/cache/accepted-after-1.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/accepted-after-1.log](../docs/audit/session-switch/cache/accepted-after-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/accepted-after-1.png](../docs/audit/session-switch/cache/accepted-after-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/accepted-after-2-cold.png](../docs/audit/session-switch/cache/accepted-after-2-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/accepted-after-2.json](../docs/audit/session-switch/cache/accepted-after-2.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/accepted-after-2.log](../docs/audit/session-switch/cache/accepted-after-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/accepted-after-2.png](../docs/audit/session-switch/cache/accepted-after-2.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/accepted-after-3-cold.png](../docs/audit/session-switch/cache/accepted-after-3-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/accepted-after-3.json](../docs/audit/session-switch/cache/accepted-after-3.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/accepted-after-3.log](../docs/audit/session-switch/cache/accepted-after-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/accepted-after-3.png](../docs/audit/session-switch/cache/accepted-after-3.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/accepted-before-1-cold.png](../docs/audit/session-switch/cache/accepted-before-1-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/accepted-before-1.json](../docs/audit/session-switch/cache/accepted-before-1.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/accepted-before-1.log](../docs/audit/session-switch/cache/accepted-before-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/accepted-before-1.png](../docs/audit/session-switch/cache/accepted-before-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/accepted-before-2-cold.png](../docs/audit/session-switch/cache/accepted-before-2-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/accepted-before-2.json](../docs/audit/session-switch/cache/accepted-before-2.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/accepted-before-2.log](../docs/audit/session-switch/cache/accepted-before-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/accepted-before-2.png](../docs/audit/session-switch/cache/accepted-before-2.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/accepted-before-3-cold.png](../docs/audit/session-switch/cache/accepted-before-3-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/accepted-before-3.json](../docs/audit/session-switch/cache/accepted-before-3.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/accepted-before-3.log](../docs/audit/session-switch/cache/accepted-before-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/accepted-before-3.png](../docs/audit/session-switch/cache/accepted-before-3.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/accepted-runs.log](../docs/audit/session-switch/cache/accepted-runs.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/accepted-runs.py](../docs/audit/session-switch/cache/accepted-runs.py) | 代码模块 accepted-runs | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/before-1.json](../docs/audit/session-switch/cache/before-1.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/before-1.log](../docs/audit/session-switch/cache/before-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/before-2.json](../docs/audit/session-switch/cache/before-2.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/before-2.log](../docs/audit/session-switch/cache/before-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/before-3.json](../docs/audit/session-switch/cache/before-3.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/before-3.log](../docs/audit/session-switch/cache/before-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/cache-1.json](../docs/audit/session-switch/cache/cache-1.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/cache-1.log](../docs/audit/session-switch/cache/cache-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/cache-2.json](../docs/audit/session-switch/cache/cache-2.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/cache-2.log](../docs/audit/session-switch/cache/cache-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/cache-3.json](../docs/audit/session-switch/cache/cache-3.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/cache-3.log](../docs/audit/session-switch/cache/cache-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/display-probe-1.log](../docs/audit/session-switch/cache/display-probe-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/final-after-1.json](../docs/audit/session-switch/cache/final-after-1.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/final-after-1.log](../docs/audit/session-switch/cache/final-after-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/final-after-2.json](../docs/audit/session-switch/cache/final-after-2.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/final-after-2.log](../docs/audit/session-switch/cache/final-after-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/final-after-3.json](../docs/audit/session-switch/cache/final-after-3.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/final-after-3.log](../docs/audit/session-switch/cache/final-after-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/final-before-1.json](../docs/audit/session-switch/cache/final-before-1.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/final-before-1.log](../docs/audit/session-switch/cache/final-before-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/final-before-2.json](../docs/audit/session-switch/cache/final-before-2.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/final-before-2.log](../docs/audit/session-switch/cache/final-before-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/final-before-3.json](../docs/audit/session-switch/cache/final-before-3.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/final-before-3.log](../docs/audit/session-switch/cache/final-before-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/final-groups.md](../docs/audit/session-switch/cache/final-groups.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/final-release-exits.json](../docs/audit/session-switch/cache/final-release-exits.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/final-release.py](../docs/audit/session-switch/cache/final-release.py) | 代码模块 final-release | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/final-summary.json](../docs/audit/session-switch/cache/final-summary.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/final-summary.log](../docs/audit/session-switch/cache/final-summary.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/final-summary.py](../docs/audit/session-switch/cache/final-summary.py) | 代码模块 final-summary | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/geometry-cold.png](../docs/audit/session-switch/cache/geometry-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/geometry.json](../docs/audit/session-switch/cache/geometry.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/geometry.log](../docs/audit/session-switch/cache/geometry.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/geometry.png](../docs/audit/session-switch/cache/geometry.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/geometry.py](../docs/audit/session-switch/cache/geometry.py) | 代码模块 geometry | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/groups.md](../docs/audit/session-switch/cache/groups.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/measure.py](../docs/audit/session-switch/cache/measure.py) | 代码模块 measure | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/post-test-exits.json](../docs/audit/session-switch/cache/post-test-exits.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/precommit-checks.json](../docs/audit/session-switch/cache/precommit-checks.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/profile.json](../docs/audit/session-switch/cache/profile.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/profile.log](../docs/audit/session-switch/cache/profile.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/profile.py](../docs/audit/session-switch/cache/profile.py) | 代码模块 profile | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/pytest-final.log](../docs/audit/session-switch/cache/pytest-final.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/pytest-full.log](../docs/audit/session-switch/cache/pytest-full.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/pytest-isolated.log](../docs/audit/session-switch/cache/pytest-isolated.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/pytest-release-full.log](../docs/audit/session-switch/cache/pytest-release-full.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/pytest-targeted.log](../docs/audit/session-switch/cache/pytest-targeted.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/release-after-1-cold.png](../docs/audit/session-switch/cache/release-after-1-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/release-after-1.json](../docs/audit/session-switch/cache/release-after-1.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/release-after-1.log](../docs/audit/session-switch/cache/release-after-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/release-after-1.png](../docs/audit/session-switch/cache/release-after-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/release-after-2-cold.png](../docs/audit/session-switch/cache/release-after-2-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/release-after-2.json](../docs/audit/session-switch/cache/release-after-2.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/release-after-2.log](../docs/audit/session-switch/cache/release-after-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/release-after-2.png](../docs/audit/session-switch/cache/release-after-2.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/release-after-3-cold.png](../docs/audit/session-switch/cache/release-after-3-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/release-after-3.json](../docs/audit/session-switch/cache/release-after-3.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/release-after-3.log](../docs/audit/session-switch/cache/release-after-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/release-after-3.png](../docs/audit/session-switch/cache/release-after-3.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/release-stress.json](../docs/audit/session-switch/cache/release-stress.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/release-stress.log](../docs/audit/session-switch/cache/release-stress.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/remaining-exits.json](../docs/audit/session-switch/cache/remaining-exits.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/runs.log](../docs/audit/session-switch/cache/runs.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/stress-flush.json](../docs/audit/session-switch/cache/stress-flush.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/stress-flush.log](../docs/audit/session-switch/cache/stress-flush.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/stress-flush.py](../docs/audit/session-switch/cache/stress-flush.py) | 代码模块 stress-flush | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/stress.json](../docs/audit/session-switch/cache/stress.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/stress.log](../docs/audit/session-switch/cache/stress.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/stress.py](../docs/audit/session-switch/cache/stress.py) | 代码模块 stress | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/summarize.py](../docs/audit/session-switch/cache/summarize.py) | 代码模块 summarize | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/summary.json](../docs/audit/session-switch/cache/summary.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cache/summary.log](../docs/audit/session-switch/cache/summary.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/DATA.md](../docs/audit/session-switch/cold-path/DATA.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/REPORT.md](../docs/audit/session-switch/cold-path/REPORT.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/baseline-1-cold.png](../docs/audit/session-switch/cold-path/baseline-1-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/baseline-1.json](../docs/audit/session-switch/cold-path/baseline-1.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/baseline-1.log](../docs/audit/session-switch/cold-path/baseline-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/baseline-1.png](../docs/audit/session-switch/cold-path/baseline-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/baseline-2-cold.png](../docs/audit/session-switch/cold-path/baseline-2-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/baseline-2.json](../docs/audit/session-switch/cold-path/baseline-2.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/baseline-2.log](../docs/audit/session-switch/cold-path/baseline-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/baseline-2.png](../docs/audit/session-switch/cold-path/baseline-2.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/baseline-3-cold.png](../docs/audit/session-switch/cold-path/baseline-3-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/baseline-3.json](../docs/audit/session-switch/cold-path/baseline-3.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/baseline-3.log](../docs/audit/session-switch/cold-path/baseline-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/baseline-3.png](../docs/audit/session-switch/cold-path/baseline-3.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/batch-1-cold.png](../docs/audit/session-switch/cold-path/batch-1-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/batch-1.json](../docs/audit/session-switch/cold-path/batch-1.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/batch-1.log](../docs/audit/session-switch/cold-path/batch-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/batch-1.png](../docs/audit/session-switch/cold-path/batch-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/batch-2-cold.png](../docs/audit/session-switch/cold-path/batch-2-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/batch-2.json](../docs/audit/session-switch/cold-path/batch-2.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/batch-2.log](../docs/audit/session-switch/cold-path/batch-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/batch-2.png](../docs/audit/session-switch/cold-path/batch-2.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/batch-3-cold.png](../docs/audit/session-switch/cold-path/batch-3-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/batch-3.json](../docs/audit/session-switch/cold-path/batch-3.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/batch-3.log](../docs/audit/session-switch/cold-path/batch-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/batch-3.png](../docs/audit/session-switch/cold-path/batch-3.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/batch.patch](../docs/audit/session-switch/cold-path/batch.patch) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/checks.json](../docs/audit/session-switch/cold-path/checks.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/deferred-1-cold.png](../docs/audit/session-switch/cold-path/deferred-1-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/deferred-1.json](../docs/audit/session-switch/cold-path/deferred-1.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/deferred-1.log](../docs/audit/session-switch/cold-path/deferred-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/deferred-1.png](../docs/audit/session-switch/cold-path/deferred-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/deferred-2-cold.png](../docs/audit/session-switch/cold-path/deferred-2-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/deferred-2.json](../docs/audit/session-switch/cold-path/deferred-2.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/deferred-2.log](../docs/audit/session-switch/cold-path/deferred-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/deferred-2.png](../docs/audit/session-switch/cold-path/deferred-2.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/deferred-3-cold.png](../docs/audit/session-switch/cold-path/deferred-3-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/deferred-3.json](../docs/audit/session-switch/cold-path/deferred-3.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/deferred-3.log](../docs/audit/session-switch/cold-path/deferred-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/deferred-3.png](../docs/audit/session-switch/cold-path/deferred-3.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/deferred.patch](../docs/audit/session-switch/cold-path/deferred.patch) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/exits.json](../docs/audit/session-switch/cold-path/exits.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/measure.py](../docs/audit/session-switch/cold-path/measure.py) | 代码模块 measure | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/pytest.log](../docs/audit/session-switch/cold-path/pytest.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/retained-1-cold.png](../docs/audit/session-switch/cold-path/retained-1-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/retained-1.json](../docs/audit/session-switch/cold-path/retained-1.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/retained-1.log](../docs/audit/session-switch/cold-path/retained-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/retained-1.png](../docs/audit/session-switch/cold-path/retained-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/retained-2-cold.png](../docs/audit/session-switch/cold-path/retained-2-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/retained-2.json](../docs/audit/session-switch/cold-path/retained-2.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/retained-2.log](../docs/audit/session-switch/cold-path/retained-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/retained-2.png](../docs/audit/session-switch/cold-path/retained-2.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/retained-3-cold.png](../docs/audit/session-switch/cold-path/retained-3-cold.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/retained-3.json](../docs/audit/session-switch/cold-path/retained-3.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/retained-3.log](../docs/audit/session-switch/cold-path/retained-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/retained-3.png](../docs/audit/session-switch/cold-path/retained-3.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/run.log](../docs/audit/session-switch/cold-path/run.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/run.py](../docs/audit/session-switch/cold-path/run.py) | 代码模块 run | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/summarize.py](../docs/audit/session-switch/cold-path/summarize.py) | 代码模块 summarize | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/summary.json](../docs/audit/session-switch/cold-path/summary.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/summary.log](../docs/audit/session-switch/cold-path/summary.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/verify-exits.json](../docs/audit/session-switch/cold-path/verify-exits.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/verify.log](../docs/audit/session-switch/cold-path/verify.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/cold-path/verify.py](../docs/audit/session-switch/cold-path/verify.py) | 代码模块 verify | 随对应职责变更维护 |
| [docs/audit/session-switch/comparison.txt](../docs/audit/session-switch/comparison.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/REPORT.md](../docs/audit/session-switch/costs/REPORT.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/a-events.json](../docs/audit/session-switch/costs/a-events.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/a-events.log](../docs/audit/session-switch/costs/a-events.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/a-events.py](../docs/audit/session-switch/costs/a-events.py) | 代码模块 a-events | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/a.json](../docs/audit/session-switch/costs/a.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/a.log](../docs/audit/session-switch/costs/a.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/before-1.json](../docs/audit/session-switch/costs/before-1.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/before-1.log](../docs/audit/session-switch/costs/before-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/before-1.png](../docs/audit/session-switch/costs/before-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/before-2.json](../docs/audit/session-switch/costs/before-2.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/before-2.log](../docs/audit/session-switch/costs/before-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/before-2.png](../docs/audit/session-switch/costs/before-2.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/before-3.json](../docs/audit/session-switch/costs/before-3.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/before-3.log](../docs/audit/session-switch/costs/before-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/before-3.png](../docs/audit/session-switch/costs/before-3.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/block.log](../docs/audit/session-switch/costs/block.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/profile.json](../docs/audit/session-switch/costs/profile.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/profile.log](../docs/audit/session-switch/costs/profile.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/profile.py](../docs/audit/session-switch/costs/profile.py) | 代码模块 profile | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/pytest-full.log](../docs/audit/session-switch/costs/pytest-full.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/reverse.log](../docs/audit/session-switch/costs/reverse.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/switch.py](../docs/audit/session-switch/costs/switch.py) | 代码模块 switch | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/sync-1.json](../docs/audit/session-switch/costs/sync-1.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/sync-1.log](../docs/audit/session-switch/costs/sync-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/sync-1.png](../docs/audit/session-switch/costs/sync-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/sync-2.json](../docs/audit/session-switch/costs/sync-2.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/sync-2.log](../docs/audit/session-switch/costs/sync-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/sync-2.png](../docs/audit/session-switch/costs/sync-2.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/sync-3.json](../docs/audit/session-switch/costs/sync-3.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/sync-3.log](../docs/audit/session-switch/costs/sync-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/sync-3.png](../docs/audit/session-switch/costs/sync-3.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/sync-runs.log](../docs/audit/session-switch/costs/sync-runs.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/sync-runs.py](../docs/audit/session-switch/costs/sync-runs.py) | 代码模块 sync-runs | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/undo.log](../docs/audit/session-switch/costs/undo.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/costs/verification.txt](../docs/audit/session-switch/costs/verification.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/environment.txt](../docs/audit/session-switch/environment.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/final-1.json](../docs/audit/session-switch/final-1.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/final-1.log](../docs/audit/session-switch/final-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/final-2.json](../docs/audit/session-switch/final-2.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/final-2.log](../docs/audit/session-switch/final-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/final-3.json](../docs/audit/session-switch/final-3.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/final-3.log](../docs/audit/session-switch/final-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/final.png](../docs/audit/session-switch/final.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/REPORT.md](../docs/audit/session-switch/followup/REPORT.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/a-after-selected.png](../docs/audit/session-switch/followup/a-after-selected.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/a-after.json](../docs/audit/session-switch/followup/a-after.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/a-after.log](../docs/audit/session-switch/followup/a-after.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/a-after.png](../docs/audit/session-switch/followup/a-after.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/a-before-selected.png](../docs/audit/session-switch/followup/a-before-selected.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/a-before.json](../docs/audit/session-switch/followup/a-before.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/a-before.log](../docs/audit/session-switch/followup/a-before.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/a-before.png](../docs/audit/session-switch/followup/a-before.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/a-final-runs.log](../docs/audit/session-switch/followup/a-final-runs.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/a-final-runs.py](../docs/audit/session-switch/followup/a-final-runs.py) | 代码模块 a-final-runs | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/a-scale.svg](../docs/audit/session-switch/followup/a-scale.svg) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/b-after-1.json](../docs/audit/session-switch/followup/b-after-1.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/b-after-1.log](../docs/audit/session-switch/followup/b-after-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/b-after-1.png](../docs/audit/session-switch/followup/b-after-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/b-after-2.json](../docs/audit/session-switch/followup/b-after-2.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/b-after-2.log](../docs/audit/session-switch/followup/b-after-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/b-after-2.png](../docs/audit/session-switch/followup/b-after-2.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/b-after-3.json](../docs/audit/session-switch/followup/b-after-3.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/b-after-3.log](../docs/audit/session-switch/followup/b-after-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/b-after-3.png](../docs/audit/session-switch/followup/b-after-3.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/b-before-1.json](../docs/audit/session-switch/followup/b-before-1.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/b-before-1.log](../docs/audit/session-switch/followup/b-before-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/b-before-1.png](../docs/audit/session-switch/followup/b-before-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/b-before-2.json](../docs/audit/session-switch/followup/b-before-2.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/b-before-2.log](../docs/audit/session-switch/followup/b-before-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/b-before-2.png](../docs/audit/session-switch/followup/b-before-2.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/b-before-3.json](../docs/audit/session-switch/followup/b-before-3.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/b-before-3.log](../docs/audit/session-switch/followup/b-before-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/b-before-3.png](../docs/audit/session-switch/followup/b-before-3.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/pytest-clean.log](../docs/audit/session-switch/followup/pytest-clean.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/pytest-dispose.log](../docs/audit/session-switch/followup/pytest-dispose.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/pytest-first-exit139.log](../docs/audit/session-switch/followup/pytest-first-exit139.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/pytest-values.log](../docs/audit/session-switch/followup/pytest-values.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/pytest.log](../docs/audit/session-switch/followup/pytest.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/rejected-transfer-runs.log](../docs/audit/session-switch/followup/rejected-transfer-runs.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/selection.py](../docs/audit/session-switch/followup/selection.py) | 代码模块 selection | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/summary.txt](../docs/audit/session-switch/followup/summary.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/switch.py](../docs/audit/session-switch/followup/switch.py) | 代码模块 switch | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/values-runs.log](../docs/audit/session-switch/followup/values-runs.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/values-runs.py](../docs/audit/session-switch/followup/values-runs.py) | 代码模块 values-runs | 随对应职责变更维护 |
| [docs/audit/session-switch/followup/verification.txt](../docs/audit/session-switch/followup/verification.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/REPORT.md](../docs/audit/session-switch/idle-prefetch/REPORT.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/archive-manifest.json](../docs/audit/session-switch/idle-prefetch/archive-manifest.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/baseline-1-initial.png](../docs/audit/session-switch/idle-prefetch/baseline-1-initial.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/baseline-1.json](../docs/audit/session-switch/idle-prefetch/baseline-1.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/baseline-1.log](../docs/audit/session-switch/idle-prefetch/baseline-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/baseline-1.png](../docs/audit/session-switch/idle-prefetch/baseline-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/baseline-2-initial.png](../docs/audit/session-switch/idle-prefetch/baseline-2-initial.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/baseline-2.json](../docs/audit/session-switch/idle-prefetch/baseline-2.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/baseline-2.log](../docs/audit/session-switch/idle-prefetch/baseline-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/baseline-2.png](../docs/audit/session-switch/idle-prefetch/baseline-2.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/baseline-3-initial.png](../docs/audit/session-switch/idle-prefetch/baseline-3-initial.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/baseline-3.json](../docs/audit/session-switch/idle-prefetch/baseline-3.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/baseline-3.log](../docs/audit/session-switch/idle-prefetch/baseline-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/baseline-3.png](../docs/audit/session-switch/idle-prefetch/baseline-3.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/cancel-initial.png](../docs/audit/session-switch/idle-prefetch/cancel-initial.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/cancel-probe.py](../docs/audit/session-switch/idle-prefetch/cancel-probe.py) | 代码模块 cancel-probe | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/cancel.json](../docs/audit/session-switch/idle-prefetch/cancel.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/cancel.log](../docs/audit/session-switch/idle-prefetch/cancel.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/cancel.png](../docs/audit/session-switch/idle-prefetch/cancel.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/closeout-checks.json](../docs/audit/session-switch/idle-prefetch/closeout-checks.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/control2-1-initial.png](../docs/audit/session-switch/idle-prefetch/control2-1-initial.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/control2-1.json](../docs/audit/session-switch/idle-prefetch/control2-1.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/control2-1.log](../docs/audit/session-switch/idle-prefetch/control2-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/control2-1.png](../docs/audit/session-switch/idle-prefetch/control2-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/control2-2-initial.png](../docs/audit/session-switch/idle-prefetch/control2-2-initial.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/control2-2.json](../docs/audit/session-switch/idle-prefetch/control2-2.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/control2-2.log](../docs/audit/session-switch/idle-prefetch/control2-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/control2-2.png](../docs/audit/session-switch/idle-prefetch/control2-2.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/control2-3-initial.png](../docs/audit/session-switch/idle-prefetch/control2-3-initial.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/control2-3.json](../docs/audit/session-switch/idle-prefetch/control2-3.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/control2-3.log](../docs/audit/session-switch/idle-prefetch/control2-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/control2-3.png](../docs/audit/session-switch/idle-prefetch/control2-3.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/exits.json](../docs/audit/session-switch/idle-prefetch/exits.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/finish.log](../docs/audit/session-switch/idle-prefetch/finish.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/finish.py](../docs/audit/session-switch/idle-prefetch/finish.py) | 代码模块 finish | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/idle2-1-initial.png](../docs/audit/session-switch/idle-prefetch/idle2-1-initial.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/idle2-1.json](../docs/audit/session-switch/idle-prefetch/idle2-1.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/idle2-1.log](../docs/audit/session-switch/idle-prefetch/idle2-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/idle2-1.png](../docs/audit/session-switch/idle-prefetch/idle2-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/idle2-2-initial.png](../docs/audit/session-switch/idle-prefetch/idle2-2-initial.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/idle2-2.json](../docs/audit/session-switch/idle-prefetch/idle2-2.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/idle2-2.log](../docs/audit/session-switch/idle-prefetch/idle2-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/idle2-2.png](../docs/audit/session-switch/idle-prefetch/idle2-2.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/idle2-3-initial.png](../docs/audit/session-switch/idle-prefetch/idle2-3-initial.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/idle2-3.json](../docs/audit/session-switch/idle-prefetch/idle2-3.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/idle2-3.log](../docs/audit/session-switch/idle-prefetch/idle2-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/idle2-3.png](../docs/audit/session-switch/idle-prefetch/idle2-3.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/input2-1-initial.png](../docs/audit/session-switch/idle-prefetch/input2-1-initial.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/input2-1.json](../docs/audit/session-switch/idle-prefetch/input2-1.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/input2-1.log](../docs/audit/session-switch/idle-prefetch/input2-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/input2-1.png](../docs/audit/session-switch/idle-prefetch/input2-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/input2-2-initial.png](../docs/audit/session-switch/idle-prefetch/input2-2-initial.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/input2-2.json](../docs/audit/session-switch/idle-prefetch/input2-2.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/input2-2.log](../docs/audit/session-switch/idle-prefetch/input2-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/input2-2.png](../docs/audit/session-switch/idle-prefetch/input2-2.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/input2-3-initial.png](../docs/audit/session-switch/idle-prefetch/input2-3-initial.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/input2-3.json](../docs/audit/session-switch/idle-prefetch/input2-3.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/input2-3.log](../docs/audit/session-switch/idle-prefetch/input2-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/input2-3.png](../docs/audit/session-switch/idle-prefetch/input2-3.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/prefetch-1-initial.png](../docs/audit/session-switch/idle-prefetch/prefetch-1-initial.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/prefetch-1.json](../docs/audit/session-switch/idle-prefetch/prefetch-1.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/prefetch-1.log](../docs/audit/session-switch/idle-prefetch/prefetch-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/prefetch-1.png](../docs/audit/session-switch/idle-prefetch/prefetch-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/prefetch-2-initial.png](../docs/audit/session-switch/idle-prefetch/prefetch-2-initial.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/prefetch-2.json](../docs/audit/session-switch/idle-prefetch/prefetch-2.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/prefetch-2.log](../docs/audit/session-switch/idle-prefetch/prefetch-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/prefetch-2.png](../docs/audit/session-switch/idle-prefetch/prefetch-2.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/prefetch-3-initial.png](../docs/audit/session-switch/idle-prefetch/prefetch-3-initial.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/prefetch-3.json](../docs/audit/session-switch/idle-prefetch/prefetch-3.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/prefetch-3.log](../docs/audit/session-switch/idle-prefetch/prefetch-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/prefetch-3.png](../docs/audit/session-switch/idle-prefetch/prefetch-3.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/probe.py](../docs/audit/session-switch/idle-prefetch/probe.py) | 代码模块 probe | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/pytest-closeout.log](../docs/audit/session-switch/idle-prefetch/pytest-closeout.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/pytest-interrupted.log](../docs/audit/session-switch/idle-prefetch/pytest-interrupted.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/run.log](../docs/audit/session-switch/idle-prefetch/run.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/run.py](../docs/audit/session-switch/idle-prefetch/run.py) | 代码模块 run | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/run2.log](../docs/audit/session-switch/idle-prefetch/run2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/run2.py](../docs/audit/session-switch/idle-prefetch/run2.py) | 代码模块 run2 | 随对应职责变更维护 |
| [docs/audit/session-switch/idle-prefetch/summary.json](../docs/audit/session-switch/idle-prefetch/summary.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/measure.py](../docs/audit/session-switch/measure.py) | 代码模块 measure | 随对应职责变更维护 |
| [docs/audit/session-switch/profile.txt](../docs/audit/session-switch/profile.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/push-validation/REPORT.md](../docs/audit/session-switch/push-validation/REPORT.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/push-validation/final-1.json](../docs/audit/session-switch/push-validation/final-1.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/push-validation/final-1.log](../docs/audit/session-switch/push-validation/final-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/push-validation/final-1.png](../docs/audit/session-switch/push-validation/final-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/push-validation/final-2.json](../docs/audit/session-switch/push-validation/final-2.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/push-validation/final-2.log](../docs/audit/session-switch/push-validation/final-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/push-validation/final-2.png](../docs/audit/session-switch/push-validation/final-2.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/push-validation/final-3.json](../docs/audit/session-switch/push-validation/final-3.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/push-validation/final-3.log](../docs/audit/session-switch/push-validation/final-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/push-validation/final-3.png](../docs/audit/session-switch/push-validation/final-3.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/push-validation/preflight.txt](../docs/audit/session-switch/push-validation/preflight.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/push-validation/pytest-full.log](../docs/audit/session-switch/push-validation/pytest-full.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/push-validation/summary.json](../docs/audit/session-switch/push-validation/summary.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/push-validation/verify.log](../docs/audit/session-switch/push-validation/verify.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/push-validation/verify.py](../docs/audit/session-switch/push-validation/verify.py) | 代码模块 verify | 随对应职责变更维护 |
| [docs/audit/session-switch/pytest.log](../docs/audit/session-switch/pytest.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/A-rejected.patch](../docs/audit/session-switch/slices/A-rejected.patch) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/A.md](../docs/audit/session-switch/slices/A.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/B.md](../docs/audit/session-switch/slices/B.md) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/Selection-rejected.js.txt](../docs/audit/session-switch/slices/Selection-rejected.js.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/a-after.json](../docs/audit/session-switch/slices/a-after.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/a-after.log](../docs/audit/session-switch/slices/a-after.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/a-before-selected.png](../docs/audit/session-switch/slices/a-before-selected.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/a-before.json](../docs/audit/session-switch/slices/a-before.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/a-before.log](../docs/audit/session-switch/slices/a-before.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/a-delivery.json](../docs/audit/session-switch/slices/a-delivery.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/a-delivery.log](../docs/audit/session-switch/slices/a-delivery.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/a-final.json](../docs/audit/session-switch/slices/a-final.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/a-final.log](../docs/audit/session-switch/slices/a-final.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/a-last-selected.png](../docs/audit/session-switch/slices/a-last-selected.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/a-last.json](../docs/audit/session-switch/slices/a-last.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/a-last.log](../docs/audit/session-switch/slices/a-last.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/a-repeat.json](../docs/audit/session-switch/slices/a-repeat.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/a-repeat.log](../docs/audit/session-switch/slices/a-repeat.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/a-runs.log](../docs/audit/session-switch/slices/a-runs.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/b-after-1.json](../docs/audit/session-switch/slices/b-after-1.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/b-after-1.log](../docs/audit/session-switch/slices/b-after-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/b-after-1.png](../docs/audit/session-switch/slices/b-after-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/b-after-2.json](../docs/audit/session-switch/slices/b-after-2.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/b-after-2.log](../docs/audit/session-switch/slices/b-after-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/b-after-2.png](../docs/audit/session-switch/slices/b-after-2.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/b-after-3.json](../docs/audit/session-switch/slices/b-after-3.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/b-after-3.log](../docs/audit/session-switch/slices/b-after-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/b-after-3.png](../docs/audit/session-switch/slices/b-after-3.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/b-before-1.json](../docs/audit/session-switch/slices/b-before-1.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/b-before-1.log](../docs/audit/session-switch/slices/b-before-1.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/b-before-1.png](../docs/audit/session-switch/slices/b-before-1.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/b-before-2.json](../docs/audit/session-switch/slices/b-before-2.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/b-before-2.log](../docs/audit/session-switch/slices/b-before-2.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/b-before-2.png](../docs/audit/session-switch/slices/b-before-2.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/b-before-3.json](../docs/audit/session-switch/slices/b-before-3.json) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/b-before-3.log](../docs/audit/session-switch/slices/b-before-3.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/b-before-3.png](../docs/audit/session-switch/slices/b-before-3.png) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/b-retained-runs.log](../docs/audit/session-switch/slices/b-retained-runs.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/b-retained-runs.py](../docs/audit/session-switch/slices/b-retained-runs.py) | 代码模块 b-retained-runs | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/lookup-test.log](../docs/audit/session-switch/slices/lookup-test.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/lookup-test.py.txt](../docs/audit/session-switch/slices/lookup-test.py.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/pytest-retained.log](../docs/audit/session-switch/slices/pytest-retained.log) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/selection.py](../docs/audit/session-switch/slices/selection.py) | 代码模块 selection | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/switch.py](../docs/audit/session-switch/slices/switch.py) | 代码模块 switch | 随对应职责变更维护 |
| [docs/audit/session-switch/slices/verification.txt](../docs/audit/session-switch/slices/verification.txt) | 项目设计、操作说明或历史验证证据 | 随对应职责变更维护 |
| [out/TEST-REPORT.md](../out/TEST-REPORT.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/REPORT.md](../out/ab-closeout/REPORT.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/a-images.log](../out/ab-closeout/a-images.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/a-push.log](../out/ab-closeout/a-push.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/a-push.rc](../out/ab-closeout/a-push.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/a-regression.log](../out/ab-closeout/a-regression.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/a-regression.rc](../out/ab-closeout/a-regression.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/a-remote.log](../out/ab-closeout/a-remote.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/a-tests.log](../out/ab-closeout/a-tests.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/a-tests.rc](../out/ab-closeout/a-tests.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/a/code-end.png](../out/ab-closeout/a/code-end.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/a/code-start.png](../out/ab-closeout/a/code-start.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/after-image-detail.png](../out/ab-closeout/after-image-detail.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/b-after-diff.log](../out/ab-closeout/b-after-diff.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/b-after-diff.rc](../out/ab-closeout/b-after-diff.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/b-after-shot.log](../out/ab-closeout/b-after-shot.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/b-after-shot.rc](../out/ab-closeout/b-after-shot.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/b-after/chat.png](../out/ab-closeout/b-after/chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/b-before-diff.log](../out/ab-closeout/b-before-diff.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/b-before-diff.rc](../out/ab-closeout/b-before-diff.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/b-before-shot.log](../out/ab-closeout/b-before-shot.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/b-before-shot.rc](../out/ab-closeout/b-before-shot.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/b-before/chat.png](../out/ab-closeout/b-before/chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/b-image-metrics.log](../out/ab-closeout/b-image-metrics.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/b-probe/broken-image.png](../out/ab-closeout/b-probe/broken-image.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/b-push.log](../out/ab-closeout/b-push.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/b-push.rc](../out/ab-closeout/b-push.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/b-remote.log](../out/ab-closeout/b-remote.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/b-tests.log](../out/ab-closeout/b-tests.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/b-tests.rc](../out/ab-closeout/b-tests.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/before-image-detail.png](../out/ab-closeout/before-image-detail.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/deva-code-css.log](../out/ab-closeout/deva-code-css.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/deva-icon-match.log](../out/ab-closeout/deva-icon-match.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/deva-image-component.log](../out/ab-closeout/deva-image-component.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/deva-image-css.log](../out/ab-closeout/deva-image-css.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/deva-image-detail.png](../out/ab-closeout/deva-image-detail.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/deva-image-live-radius0.png](../out/ab-closeout/deva-image-live-radius0.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/deva-image-live.json](../out/ab-closeout/deva-image-live.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/deva-image-live.log](../out/ab-closeout/deva-image-live.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/deva-image-live.png](../out/ab-closeout/deva-image-live.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/deva-image-live.rc](../out/ab-closeout/deva-image-live.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/deva-native-broken.png](../out/ab-closeout/deva-native-broken.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/deva-radius-check.log](../out/ab-closeout/deva-radius-check.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/full-clean.log](../out/ab-closeout/full-clean.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/full-clean.rc](../out/ab-closeout/full-clean.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/full-environment-evidence.log](../out/ab-closeout/full-environment-evidence.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/full-root-summary.log](../out/ab-closeout/full-root-summary.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/full-root.log](../out/ab-closeout/full-root.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/full-root.rc](../out/ab-closeout/full-root.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/full-tested-head.log](../out/ab-closeout/full-tested-head.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/measure_b.py](../out/ab-closeout/measure_b.py) | 代码模块 measure_b | 随对应职责变更维护 |
| [out/ab-closeout/name-baseline-proof.log](../out/ab-closeout/name-baseline-proof.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/name-isolated.log](../out/ab-closeout/name-isolated.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/name-isolated.rc](../out/ab-closeout/name-isolated.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/name-offenders.json](../out/ab-closeout/name-offenders.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ab-closeout/run_final_head.py](../out/ab-closeout/run_final_head.py) | Export the current HEAD under .tmp, verify sources, run the whole suite. | 随对应职责变更维护 |
| [out/audit-model-path/REPORT-CHAT-FILES.md](../out/audit-model-path/REPORT-CHAT-FILES.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chat-files/REPORT.md](../out/chat-files/REPORT.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chat-files/fixture.log](../out/chat-files/fixture.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chat-files/make_fixture.py](../out/chat-files/make_fixture.py) | 为 QML 附件贴片 / 交付卡的实跑截图造夹具（临时 HOME，不碰真实 ~/.ai_upper）。 | 随对应职责变更维护 |
| [out/chat-files/probe-qml-deliverables.log](../out/chat-files/probe-qml-deliverables.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chat-files/probe-qml-slots.log](../out/chat-files/probe-qml-slots.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chat-files/probe_qml_deliverables.py](../out/chat-files/probe_qml_deliverables.py) | QML 默认入口的实跑取证：附件贴片 / 交付卡 / 三个动作按钮 / 回形针。 | 随对应职责变更维护 |
| [out/chat-files/probe_qml_slots.py](../out/chat-files/probe_qml_slots.py) | QML 桥实测：回形针真弹 QFileDialog、附件随消息落盘、交付卡三个按钮的真实返回。 | 随对应职责变更维护 |
| [out/chat-files/probe_web_deliverables.py](../out/chat-files/probe_web_deliverables.py) | web 入口实证：交付卡真的接通了（不再是 0 B / 通道未接入）。 | 随对应职责变更维护 |
| [out/chat-files/pytest-full.log](../out/chat-files/pytest-full.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chat-files/qml-attachments-deliverables.png](../out/chat-files/qml-attachments-deliverables.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chat-files/qml-chat-files-after-send.png](../out/chat-files/qml-chat-files-after-send.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chat-files/qml-chat-files-pending.png](../out/chat-files/qml-chat-files-pending.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chat-files/qml-chat-files.png](../out/chat-files/qml-chat-files.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chat-files/qml-file-dialog.png](../out/chat-files/qml-file-dialog.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chat-files/qml-run.log](../out/chat-files/qml-run.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chat-files/seed_chat_files.py](../out/chat-files/seed_chat_files.py) | 为「聊天消息里的文件输出」证据跑准备一份真实数据目录（只写目标目录）。 | 随对应职责变更维护 |
| [out/chat-files/web-deliverables-live.png](../out/chat-files/web-deliverables-live.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chat-files/web-deliverables-probe.log](../out/chat-files/web-deliverables-probe.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/REPORT.md](../out/chrome-upgrade/REPORT.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/a-tests.log](../out/chrome-upgrade/a-tests.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/after-desktop.png](../out/chrome-upgrade/after-desktop.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/alignment-evidence.log](../out/chrome-upgrade/alignment-evidence.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/alignment-search.log](../out/chrome-upgrade/alignment-search.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/b-wm-capture.log](../out/chrome-upgrade/b-wm-capture.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/baseline.log](../out/chrome-upgrade/baseline.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/c-before.log](../out/chrome-upgrade/c-before.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/c-tests.log](../out/chrome-upgrade/c-tests.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/c-tests.rc](../out/chrome-upgrade/c-tests.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/changes.log](../out/chrome-upgrade/changes.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/chat-icons-2x.png](../out/chrome-upgrade/chat-icons-2x.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/chat-wm.png](../out/chrome-upgrade/chat-wm.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/code-check.log](../out/chrome-upgrade/code-check.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/current-changed-files.tsv](../out/chrome-upgrade/current-changed-files.tsv) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/current-numstat.tsv](../out/chrome-upgrade/current-numstat.tsv) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/desktop-models.diff](../out/chrome-upgrade/desktop-models.diff) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/desktop.diff](../out/chrome-upgrade/desktop.diff) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/deva-changes.log](../out/chrome-upgrade/deva-changes.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/deva-current.diff](../out/chrome-upgrade/deva-current.diff) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/deva-status.log](../out/chrome-upgrade/deva-status.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/deva-working.diff](../out/chrome-upgrade/deva-working.diff) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/empty-icons-2x.png](../out/chrome-upgrade/empty-icons-2x.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/empty-wm.png](../out/chrome-upgrade/empty-wm.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/final-app.log](../out/chrome-upgrade/final-app.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/linux-wm-actions.log](../out/chrome-upgrade/linux-wm-actions.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/linux-wm-actions.rc](../out/chrome-upgrade/linux-wm-actions.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/locations.log](../out/chrome-upgrade/locations.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/mac-reference.log](../out/chrome-upgrade/mac-reference.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/openbox.log](../out/chrome-upgrade/openbox.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/plugin-version.log](../out/chrome-upgrade/plugin-version.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/REPORT.md](../out/chrome-upgrade/port/REPORT.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/VERIFY.sh](../out/chrome-upgrade/port/VERIFY.sh) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/after-chat.log](../out/chrome-upgrade/port/after-chat.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/after-chat.png](../out/chrome-upgrade/port/after-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/after-settings-custom-model.log](../out/chrome-upgrade/port/after-settings-custom-model.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/after-settings-custom-model.png](../out/chrome-upgrade/port/after-settings-custom-model.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/after-settings-general.log](../out/chrome-upgrade/port/after-settings-general.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/after-settings-general.png](../out/chrome-upgrade/port/after-settings-general.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/after-settings-identities.log](../out/chrome-upgrade/port/after-settings-identities.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/after-settings-identities.png](../out/chrome-upgrade/port/after-settings-identities.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/after-settings-mcp.log](../out/chrome-upgrade/port/after-settings-mcp.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/after-settings-mcp.png](../out/chrome-upgrade/port/after-settings-mcp.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/after-settings-models.log](../out/chrome-upgrade/port/after-settings-models.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/after-settings-models.png](../out/chrome-upgrade/port/after-settings-models.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/baseline-archive.log](../out/chrome-upgrade/port/baseline-archive.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/baseline-extract.log](../out/chrome-upgrade/port/baseline-extract.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/before-chat.log](../out/chrome-upgrade/port/before-chat.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/before-chat.png](../out/chrome-upgrade/port/before-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/before-settings-general.log](../out/chrome-upgrade/port/before-settings-general.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/before-settings-general.png](../out/chrome-upgrade/port/before-settings-general.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/before-settings-models.log](../out/chrome-upgrade/port/before-settings-models.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/before-settings-models.png](../out/chrome-upgrade/port/before-settings-models.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/change-stat.log](../out/chrome-upgrade/port/change-stat.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/commands-evidence.log](../out/chrome-upgrade/port/commands-evidence.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/commit.log](../out/chrome-upgrade/port/commit.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/conflict-final.log](../out/chrome-upgrade/port/conflict-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/conflict-final.rc](../out/chrome-upgrade/port/conflict-final.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/contracts-final.log](../out/chrome-upgrade/port/contracts-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/contracts-final.rc](../out/chrome-upgrade/port/contracts-final.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/contracts.log](../out/chrome-upgrade/port/contracts.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/deva-status-final.log](../out/chrome-upgrade/port/deva-status-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/deva-status.log](../out/chrome-upgrade/port/deva-status.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/diff-check.log](../out/chrome-upgrade/port/diff-check.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/feature-tests.log](../out/chrome-upgrade/port/feature-tests.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/features.log](../out/chrome-upgrade/port/features.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/features.rc](../out/chrome-upgrade/port/features.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/final-all.log](../out/chrome-upgrade/port/final-all.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/final-all.rc](../out/chrome-upgrade/port/final-all.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/final-diff-check.log](../out/chrome-upgrade/port/final-diff-check.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/final-qml.log](../out/chrome-upgrade/port/final-qml.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/final-qml.rc](../out/chrome-upgrade/port/final-qml.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/final-report-validation.log](../out/chrome-upgrade/port/final-report-validation.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/full-final.log](../out/chrome-upgrade/port/full-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/full-final.rc](../out/chrome-upgrade/port/full-final.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/full-pytest.log](../out/chrome-upgrade/port/full-pytest.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/full-pytest.rc](../out/chrome-upgrade/port/full-pytest.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/host-gaps.log](../out/chrome-upgrade/port/host-gaps.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/implementation-lines.log](../out/chrome-upgrade/port/implementation-lines.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/interaction-debug.log](../out/chrome-upgrade/port/interaction-debug.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/interaction-fixed.log](../out/chrome-upgrade/port/interaction-fixed.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/inventory.log](../out/chrome-upgrade/port/inventory.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/pair-after-chat.log](../out/chrome-upgrade/port/pair-after-chat.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/pair-after-chat.png](../out/chrome-upgrade/port/pair-after-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/pair-after-settings-general.log](../out/chrome-upgrade/port/pair-after-settings-general.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/pair-after-settings-general.png](../out/chrome-upgrade/port/pair-after-settings-general.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/pair-after-settings-models.log](../out/chrome-upgrade/port/pair-after-settings-models.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/pair-after-settings-models.png](../out/chrome-upgrade/port/pair-after-settings-models.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/pair-before-chat.log](../out/chrome-upgrade/port/pair-before-chat.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/pair-before-chat.png](../out/chrome-upgrade/port/pair-before-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/pair-before-settings-general.log](../out/chrome-upgrade/port/pair-before-settings-general.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/pair-before-settings-general.png](../out/chrome-upgrade/port/pair-before-settings-general.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/pair-before-settings-models.log](../out/chrome-upgrade/port/pair-before-settings-models.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/pair-before-settings-models.png](../out/chrome-upgrade/port/pair-before-settings-models.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/pair-fixture.log](../out/chrome-upgrade/port/pair-fixture.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/pair-pixels.log](../out/chrome-upgrade/port/pair-pixels.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/pair-shots.rc](../out/chrome-upgrade/port/pair-shots.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/pixels.log](../out/chrome-upgrade/port/pixels.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/publish.log](../out/chrome-upgrade/port/publish.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/push.log](../out/chrome-upgrade/port/push.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/push.rc](../out/chrome-upgrade/port/push.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/qml-final.log](../out/chrome-upgrade/port/qml-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/qml-final.rc](../out/chrome-upgrade/port/qml-final.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/qml-pytest.log](../out/chrome-upgrade/port/qml-pytest.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/qml-pytest.rc](../out/chrome-upgrade/port/qml-pytest.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/report-evidence-check.log](../out/chrome-upgrade/port/report-evidence-check.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/report-finalize.log](../out/chrome-upgrade/port/report-finalize.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/report-refinement.log](../out/chrome-upgrade/port/report-refinement.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/report-validation.log](../out/chrome-upgrade/port/report-validation.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-add.log](../out/chrome-upgrade/port/runtime-add.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-branch.log](../out/chrome-upgrade/port/runtime-branch.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-chat.png](../out/chrome-upgrade/port/runtime-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-diff-check.log](../out/chrome-upgrade/port/runtime-diff-check.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-diff-stat.log](../out/chrome-upgrade/port/runtime-diff-stat.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-first.log](../out/chrome-upgrade/port/runtime-first.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-full.log](../out/chrome-upgrade/port/runtime-full.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-full.rc](../out/chrome-upgrade/port/runtime-full.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-interaction-shot.log](../out/chrome-upgrade/port/runtime-interaction-shot.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-interaction.png](../out/chrome-upgrade/port/runtime-interaction.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-lines.log](../out/chrome-upgrade/port/runtime-lines.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-pixels.log](../out/chrome-upgrade/port/runtime-pixels.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-qml.log](../out/chrome-upgrade/port/runtime-qml.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-qml.rc](../out/chrome-upgrade/port/runtime-qml.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-second.log](../out/chrome-upgrade/port/runtime-second.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-settings-custom-model.png](../out/chrome-upgrade/port/runtime-settings-custom-model.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-settings-general.png](../out/chrome-upgrade/port/runtime-settings-general.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-settings-identities.png](../out/chrome-upgrade/port/runtime-settings-identities.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-settings-mcp.png](../out/chrome-upgrade/port/runtime-settings-mcp.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-settings-models.png](../out/chrome-upgrade/port/runtime-settings-models.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-shot-chat.log](../out/chrome-upgrade/port/runtime-shot-chat.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-shot-settings-custom-model.log](../out/chrome-upgrade/port/runtime-shot-settings-custom-model.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-shot-settings-general.log](../out/chrome-upgrade/port/runtime-shot-settings-general.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-shot-settings-identities.log](../out/chrome-upgrade/port/runtime-shot-settings-identities.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-shot-settings-mcp.log](../out/chrome-upgrade/port/runtime-shot-settings-mcp.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-shot-settings-models.log](../out/chrome-upgrade/port/runtime-shot-settings-models.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-shots.rc](../out/chrome-upgrade/port/runtime-shots.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-target-final.log](../out/chrome-upgrade/port/runtime-target-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-target-final.rc](../out/chrome-upgrade/port/runtime-target-final.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-target.log](../out/chrome-upgrade/port/runtime-target.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-target.rc](../out/chrome-upgrade/port/runtime-target.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-verified.log](../out/chrome-upgrade/port/runtime-verified.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/runtime-wiring-lines.log](../out/chrome-upgrade/port/runtime-wiring-lines.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/status.log](../out/chrome-upgrade/port/status.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/targeted-final.log](../out/chrome-upgrade/port/targeted-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/targeted.log](../out/chrome-upgrade/port/targeted.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/targeted.rc](../out/chrome-upgrade/port/targeted.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/ui-final.log](../out/chrome-upgrade/port/ui-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/ui-final.rc](../out/chrome-upgrade/port/ui-final.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/ui-verified.log](../out/chrome-upgrade/port/ui-verified.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/ui-verified.rc](../out/chrome-upgrade/port/ui-verified.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/port/wiring-lines.log](../out/chrome-upgrade/port/wiring-lines.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/recent-stat.log](../out/chrome-upgrade/recent-stat.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/redesign.diff](../out/chrome-upgrade/redesign.diff) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/regression.log](../out/chrome-upgrade/regression.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/regression.rc](../out/chrome-upgrade/regression.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/report-build.log](../out/chrome-upgrade/report-build.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/settings-general-icons-2x.png](../out/chrome-upgrade/settings-general-icons-2x.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/settings-general-wm.png](../out/chrome-upgrade/settings-general-wm.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/settings-models-icons-2x.png](../out/chrome-upgrade/settings-models-icons-2x.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/settings-models-wm.png](../out/chrome-upgrade/settings-models-wm.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/settings-tests.log](../out/chrome-upgrade/settings-tests.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/settings-tests.rc](../out/chrome-upgrade/settings-tests.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/status-before-commit.log](../out/chrome-upgrade/status-before-commit.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/wm-results.json](../out/chrome-upgrade/wm-results.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/chrome-upgrade/xvfb.log](../out/chrome-upgrade/xvfb.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/REPORT.md](../out/ci-fix/REPORT.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/build-ci-deps.log](../out/ci-fix/build-ci-deps.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/build-fixed-deps.log](../out/ci-fix/build-fixed-deps.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/build-run-local.log](../out/ci-fix/build-run-local.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/build-run-local2.log](../out/ci-fix/build-run-local2.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/build-run-local3.log](../out/ci-fix/build-run-local3.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/job-table-py38-round2.txt](../out/ci-fix/closeout/job-table-py38-round2.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/job-table.txt](../out/ci-fix/closeout/job-table.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/mutate_all.sh](../out/ci-fix/closeout/mutate_all.sh) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/py38-authoritative-run-failure.md](../out/ci-fix/closeout/py38-authoritative-run-failure.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/py38-closeout-report-round2.md](../out/ci-fix/closeout/py38-closeout-report-round2.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/py38-closeout-report.md](../out/ci-fix/closeout/py38-closeout-report.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/py38-compat-audit.md](../out/ci-fix/closeout/py38-compat-audit.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/py38-dependency-closure-final.log](../out/ci-fix/closeout/py38-dependency-closure-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/py38-dependency-resolution.log](../out/ci-fix/closeout/py38-dependency-resolution.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/py38-import-sweep-final.log](../out/ci-fix/closeout/py38-import-sweep-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/py38-import-sweep-tools.log](../out/ci-fix/closeout/py38-import-sweep-tools.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/py38-import-sweep.log](../out/ci-fix/closeout/py38-import-sweep.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/py38-mutation-0-baseline.log](../out/ci-fix/closeout/py38-mutation-0-baseline.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/py38-mutation-1-annotated.log](../out/ci-fix/closeout/py38-mutation-1-annotated.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/py38-mutation-1-real38.log](../out/ci-fix/closeout/py38-mutation-1-real38.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/py38-mutation-2-levelmap.log](../out/ci-fix/closeout/py38-mutation-2-levelmap.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/py38-mutation-2-real38.log](../out/ci-fix/closeout/py38-mutation-2-real38.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/py38-mutation-3-real38.log](../out/ci-fix/closeout/py38-mutation-3-real38.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/py38-mutation-3-streamevent.log](../out/ci-fix/closeout/py38-mutation-3-streamevent.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/py38-mutation-4-real38.log](../out/ci-fix/closeout/py38-mutation-4-real38.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/py38-mutation-4-removesuffix.log](../out/ci-fix/closeout/py38-mutation-4-removesuffix.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/py38-mutation-5-pydantic-field.log](../out/ci-fix/closeout/py38-mutation-5-pydantic-field.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/py38-mutation-5-real38.log](../out/ci-fix/closeout/py38-mutation-5-real38.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/py38-mutation-env.log](../out/ci-fix/closeout/py38-mutation-env.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/py38-mutation-restore-check.log](../out/ci-fix/closeout/py38-mutation-restore-check.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/py38-qt-modules-evidence.log](../out/ci-fix/closeout/py38-qt-modules-evidence.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/py38fix-build.log](../out/ci-fix/closeout/py38fix-build.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/py38fix-build2.log](../out/ci-fix/closeout/py38fix-build2.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/py38fix-build3.log](../out/ci-fix/closeout/py38fix-build3.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/py38fix-final-pytest-nopatchelf.log](../out/ci-fix/closeout/py38fix-final-pytest-nopatchelf.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/py38fix-final-pytest-patchelf.log](../out/ci-fix/closeout/py38fix-final-pytest-patchelf.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/py38fix-launch.log](../out/ci-fix/closeout/py38fix-launch.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/py38fix-pytest-ci-invocation.log](../out/ci-fix/closeout/py38fix-pytest-ci-invocation.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/pytest-head-nopatchelf.log](../out/ci-fix/closeout/pytest-head-nopatchelf.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/pytest-head-patchelf.log](../out/ci-fix/closeout/pytest-head-patchelf.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/pytest-py38fix-nopatchelf.log](../out/ci-fix/closeout/pytest-py38fix-nopatchelf.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/pytest-py38fix-patchelf.log](../out/ci-fix/closeout/pytest-py38fix-patchelf.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/remote-sha.txt](../out/ci-fix/closeout/remote-sha.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/closeout/run-43610671432-authoritative.txt](../out/ci-fix/closeout/run-43610671432-authoritative.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/poll-newrun.log](../out/ci-fix/poll-newrun.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/qt-prune-arm64-repro.log](../out/ci-fix/qt-prune-arm64-repro.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43576328550-jobs.json](../out/ci-fix/run-43576328550-jobs.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43577285093-jobs.json](../out/ci-fix/run-43577285093-jobs.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43578841766-jobs-final.json](../out/ci-fix/run-43578841766-jobs-final.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43578841766-jobs.json](../out/ci-fix/run-43578841766-jobs.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43580099288-jobs.json](../out/ci-fix/run-43580099288-jobs.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43581355558-annotations/ann-132406559544.json](../out/ci-fix/run-43581355558-annotations/ann-132406559544.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43581355558-annotations/ann-132406559544.json.txt](../out/ci-fix/run-43581355558-annotations/ann-132406559544.json.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43581355558-annotations/ann-132406559566.json](../out/ci-fix/run-43581355558-annotations/ann-132406559566.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43581355558-annotations/ann-132406559566.json.txt](../out/ci-fix/run-43581355558-annotations/ann-132406559566.json.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43581355558-annotations/ann-132406559660.json](../out/ci-fix/run-43581355558-annotations/ann-132406559660.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43581355558-annotations/ann-132406559660.json.txt](../out/ci-fix/run-43581355558-annotations/ann-132406559660.json.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43581355558-jobs.json](../out/ci-fix/run-43581355558-jobs.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43583651276-annotations/ann-132413467729.json](../out/ci-fix/run-43583651276-annotations/ann-132413467729.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43583651276-annotations/ann-132413467751.json](../out/ci-fix/run-43583651276-annotations/ann-132413467751.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43583651276-jobs.json](../out/ci-fix/run-43583651276-jobs.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43583891708-annotations/ann-132414181052.json](../out/ci-fix/run-43583891708-annotations/ann-132414181052.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43583891708-annotations/ann-132414181127.json](../out/ci-fix/run-43583891708-annotations/ann-132414181127.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43583891708-annotations/ann-132414181128.json](../out/ci-fix/run-43583891708-annotations/ann-132414181128.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43583891708-jobs.json](../out/ci-fix/run-43583891708-jobs.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43586127170-annotations/ann-132420865792.json](../out/ci-fix/run-43586127170-annotations/ann-132420865792.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43586127170-annotations/ann-132420865946.json](../out/ci-fix/run-43586127170-annotations/ann-132420865946.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43586127170-annotations/ann-132420865947.json](../out/ci-fix/run-43586127170-annotations/ann-132420865947.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43586127170-annotations/ann-132420865966.json](../out/ci-fix/run-43586127170-annotations/ann-132420865966.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43586127170-annotations/ann-132420865971.json](../out/ci-fix/run-43586127170-annotations/ann-132420865971.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43586127170-annotations/ann-132420865979.json](../out/ci-fix/run-43586127170-annotations/ann-132420865979.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43586127170-annotations/ann-132420865983.json](../out/ci-fix/run-43586127170-annotations/ann-132420865983.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43586127170-annotations/ann-132420865986.json](../out/ci-fix/run-43586127170-annotations/ann-132420865986.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43586127170-annotations/ann-132420865990.json](../out/ci-fix/run-43586127170-annotations/ann-132420865990.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43586127170-annotations/ann-132420865992.json](../out/ci-fix/run-43586127170-annotations/ann-132420865992.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43586127170-annotations/ann-132420866020.json](../out/ci-fix/run-43586127170-annotations/ann-132420866020.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43586127170-annotations/ann-132420866029.json](../out/ci-fix/run-43586127170-annotations/ann-132420866029.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43586127170-annotations/ann-132420866031.json](../out/ci-fix/run-43586127170-annotations/ann-132420866031.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43586127170-annotations/ann-132420866040.json](../out/ci-fix/run-43586127170-annotations/ann-132420866040.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43586127170-annotations/ann-132426167503.json](../out/ci-fix/run-43586127170-annotations/ann-132426167503.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43586127170-jobs.json](../out/ci-fix/run-43586127170-jobs.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43588462742-annotations/ann-132427903887.json](../out/ci-fix/run-43588462742-annotations/ann-132427903887.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43588462742-annotations/ann-132427904347.json](../out/ci-fix/run-43588462742-annotations/ann-132427904347.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43588462742-annotations/ann-132427904385.json](../out/ci-fix/run-43588462742-annotations/ann-132427904385.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43588462742-annotations/ann-132427904412.json](../out/ci-fix/run-43588462742-annotations/ann-132427904412.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43588462742-annotations/ann-132427904422.json](../out/ci-fix/run-43588462742-annotations/ann-132427904422.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43588462742-annotations/ann-132427904468.json](../out/ci-fix/run-43588462742-annotations/ann-132427904468.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43588462742-annotations/ann-132427904471.json](../out/ci-fix/run-43588462742-annotations/ann-132427904471.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43588462742-annotations/ann-132427904472.json](../out/ci-fix/run-43588462742-annotations/ann-132427904472.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43588462742-annotations/ann-132427904491.json](../out/ci-fix/run-43588462742-annotations/ann-132427904491.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43588462742-annotations/ann-132427904497.json](../out/ci-fix/run-43588462742-annotations/ann-132427904497.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43588462742-annotations/ann-132427904527.json](../out/ci-fix/run-43588462742-annotations/ann-132427904527.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43588462742-annotations/ann-132427904578.json](../out/ci-fix/run-43588462742-annotations/ann-132427904578.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43588462742-annotations/ann-132427904580.json](../out/ci-fix/run-43588462742-annotations/ann-132427904580.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43588462742-annotations/ann-132427904744.json](../out/ci-fix/run-43588462742-annotations/ann-132427904744.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43588462742-annotations/ann-132432431939.json](../out/ci-fix/run-43588462742-annotations/ann-132432431939.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43588462742-jobs.json](../out/ci-fix/run-43588462742-jobs.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43599360678/annotations-3.8.10.json](../out/ci-fix/run-43599360678/annotations-3.8.10.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43599360678/annotations-arm64.json](../out/ci-fix/run-43599360678/annotations-arm64.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43599360678/poll.log](../out/ci-fix/run-43599360678/poll.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43599680074/poll-slow.log](../out/ci-fix/run-43599680074/poll-slow.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43600186928/annotations-3.8.10.json](../out/ci-fix/run-43600186928/annotations-3.8.10.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43600186928/jobs.json](../out/ci-fix/run-43600186928/jobs.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43600186928/poll-slow.log](../out/ci-fix/run-43600186928/poll-slow.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43600186928/run.json](../out/ci-fix/run-43600186928/run.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43605493485/annotations-arm64.json](../out/ci-fix/run-43605493485/annotations-arm64.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43605493485/annotations-py38.json](../out/ci-fix/run-43605493485/annotations-py38.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43605493485/jobs.json](../out/ci-fix/run-43605493485/jobs.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43605493485/poll.log](../out/ci-fix/run-43605493485/poll.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43605493485/run.json](../out/ci-fix/run-43605493485/run.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43608380890/annotations-py38.json](../out/ci-fix/run-43608380890/annotations-py38.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43608380890/artifacts.json](../out/ci-fix/run-43608380890/artifacts.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43608380890/jobs.json](../out/ci-fix/run-43608380890/jobs.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43608380890/poll.log](../out/ci-fix/run-43608380890/poll.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-43608380890/run.json](../out/ci-fix/run-43608380890/run.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-step14-fixed-deps.log](../out/ci-fix/run-step14-fixed-deps.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-step14-stale-deps.log](../out/ci-fix/run-step14-stale-deps.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/run-step14.log](../out/ci-fix/run-step14.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/step14-stale-launch.log](../out/ci-fix/step14-stale-launch.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/verify-7476558/packaged-launch.log](../out/ci-fix/verify-7476558/packaged-launch.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/verify-7476558/packaging-build-attempt1-ninja-missing.log](../out/ci-fix/verify-7476558/packaging-build-attempt1-ninja-missing.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/verify-7476558/packaging-build.log](../out/ci-fix/verify-7476558/packaging-build.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/verify-7476558/packaging-build.time](../out/ci-fix/verify-7476558/packaging-build.time) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/verify-7476558/py38-dependency-resolution.log](../out/ci-fix/verify-7476558/py38-dependency-resolution.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/verify-7476558/py38-import-sweep.log](../out/ci-fix/verify-7476558/py38-import-sweep.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/verify-7476558/py38-runtime-smoke.log](../out/ci-fix/verify-7476558/py38-runtime-smoke.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/verify-7476558/pytest-with-patchelf-missing.log](../out/ci-fix/verify-7476558/pytest-with-patchelf-missing.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/verify-7476558/pytest-with-patchelf.log](../out/ci-fix/verify-7476558/pytest-with-patchelf.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/verify-round3/bluetoothapis-closure.log](../out/ci-fix/verify-round3/bluetoothapis-closure.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/verify-round3/packaged-launch.log](../out/ci-fix/verify-round3/packaged-launch.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/verify-round3/packaging-build.log](../out/ci-fix/verify-round3/packaging-build.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/verify-round3/py38-import-sweep.log](../out/ci-fix/verify-round3/py38-import-sweep.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/verify-round3/py38-tools-import.log](../out/ci-fix/verify-round3/py38-tools-import.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/verify-round3/pytest-with-patchelf.log](../out/ci-fix/verify-round3/pytest-with-patchelf.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/verify-round3/pytest-without-patchelf.log](../out/ci-fix/verify-round3/pytest-without-patchelf.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/win-closure-bcryptprimitives-repro.log](../out/ci-fix/win-closure-bcryptprimitives-repro.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/ci-fix/win-closure-usp10-repro.log](../out/ci-fix/win-closure-usp10-repro.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/conversation-picker-lag/REPORT.md](../out/conversation-picker-lag/REPORT.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/conversation-picker-lag/SEARCH-LOG.md](../out/conversation-picker-lag/SEARCH-LOG.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/conversation-picker-lag/after-latency.log](../out/conversation-picker-lag/after-latency.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/conversation-picker-lag/after-session-1.png](../out/conversation-picker-lag/after-session-1.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/conversation-picker-lag/after-session-2.png](../out/conversation-picker-lag/after-session-2.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/conversation-picker-lag/probe_baseline.py](../out/conversation-picker-lag/probe_baseline.py) | 基线/回归共用的点击耗时测量：直接调用与 QML 点击等价的两条路径。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/probe_click.py](../out/conversation-picker-lag/probe_click.py) | 点击会话行 → 界面响应的真实耗时（offscreen 实跑，不依赖网络）。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/probe_click_split.py](../out/conversation-picker-lag/probe_click_split.py) | 真实壳上「点一下到首帧可见」的耗时，**长/短会话分开报**。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/probe_click_visible.py](../out/conversation-picker-lag/probe_click_visible.py) | 真实壳上的「点一下到首帧可见」耗时：openSession 同步段 + 紧随的首帧。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/probe_fidelity_geometry.py](../out/conversation-picker-lag/probe_fidelity_geometry.py) | -qt-user-state 的唯一差异是否影响可见排版：对照块高、行高、字体、颜色。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/probe_heavy.py](../out/conversation-picker-lag/probe_heavy.py) | 重正文场景：点进一条长对话（多轮 + 代码块 + 表格）时的点击耗时。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/probe_margin.py](../out/conversation-picker-lag/probe_margin.py) | fragment 搬运会把根框边距设成 4（QTextDocumentFragment 的默认），可见上边距多 4px。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/probe_shot_long.py](../out/conversation-picker-lag/probe_shot_long.py) | 真实壳截图：400 轮大会话里代码着色 / 表格 / 列表 / h2 下划线是否正常。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/profile_attach.py](../out/conversation-picker-lag/profile_attach.py) | 在真实 Main.qml 环境下，把一次 _render 拆成 set_markdown/attach/rehighlight/scroll。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/profile_blocksignals.py](../out/conversation-picker-lag/profile_blocksignals.py) | 策略对比：直接在 QQuickTextEdit 活动文档上渲染 vs 渲染期间屏蔽文档信号。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/profile_click.py](../out/conversation-picker-lag/profile_click.py) | 把一次点击拆成：openSession（渲染）+ _publish（列表投影/整表 setProperty）。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/profile_code_scope.py](../out/conversation-picker-lag/profile_code_scope.py) | 高亮器是否已经会把非代码块跳过？统计 highlightBlock 调用次数与 setFormat 次数。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/profile_combo.py](../out/conversation-picker-lag/profile_combo.py) | 组合方案耗时：scratch 渲染(高亮器不挂) -> 一次 insertFragment -> 目标文档一次 rehighlight。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/profile_combo_split.py](../out/conversation-picker-lag/profile_combo_split.py) | combo 方案的细分阶段：scratch 渲染 / clear+fragment / rehighlight。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/profile_fidelity.py](../out/conversation-picker-lag/profile_fidelity.py) | 验证 scratch 渲染 + insertFragment 搬运的保真度（表格/边框/图片/字符数/HTML 等价）。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/profile_fragment_fidelity.py](../out/conversation-picker-lag/profile_fragment_fidelity.py) | fragment 搬运是否保留：高亮字符格式、图片资源、表格结构。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/profile_highlighter.py](../out/conversation-picker-lag/profile_highlighter.py) | 假设：QSyntaxHighlighter 挂在目标文档上时，渲染期间的每次插入都会触发重高亮。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/profile_hl_scan.py](../out/conversation-picker-lag/profile_hl_scan.py) | fragment 搬运时，高亮器挂在目标文档上与否的代价对比。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/profile_inner.py](../out/conversation-picker-lag/profile_inner.py) | cProfile render_markdown：找出超线性来源；并按块类型分别计时。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/profile_long.py](../out/conversation-picker-lag/profile_long.py) | 直接测「点进长对话」的同步开销构成（不经 QTest，避免坐标/事件循环干扰）。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/profile_m3_fidelity.py](../out/conversation-picker-lag/profile_m3_fidelity.py) | M3 方案保真度：高亮格式、表格、图片、HTML 等价。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/profile_phases.py](../out/conversation-picker-lag/profile_phases.py) | 拆开一次 _render：set_markdown(自文档) / attach(QML 文档) / rehighlight 各占多少。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/profile_qml_doc.py](../out/conversation-picker-lag/profile_qml_doc.py) | 对比：裸 QTextDocument / 设了 textWidth 的文档 / 真实 QQuickTextEdit 文档上渲染同一份正文。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/profile_qquick.py](../out/conversation-picker-lag/profile_qquick.py) | 验证 QQuickTextEdit 活动文档慢的原因，并试一条批量替换路径。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/profile_real_options.py](../out/conversation-picker-lag/profile_real_options.py) | 候选方案（都在真实 QQuickTextEdit 活动文档上，400 轮正文）： | 随对应职责变更维护 |
| [out/conversation-picker-lag/profile_rehighlight.py](../out/conversation-picker-lag/profile_rehighlight.py) | 验证 _render 的四个阶段，特别是「渲染自身文档」时高亮器仍挂在上一份巨大 QML 文档上。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/profile_renderer_cprofile.py](../out/conversation-picker-lag/profile_renderer_cprofile.py) | cProfile 裸文档渲染 400 轮真实正文，找超线性来源。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/profile_resource_copy.py](../out/conversation-picker-lag/profile_resource_copy.py) | 干净场景：目标文档无任何先验资源时，fragment 搬运后图片资源是否还在。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/profile_rh_doc.py](../out/conversation-picker-lag/profile_rh_doc.py) | rehighlight 的代价在文档类型上吗？裸文档 vs QML 文档，以及屏蔽信号。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/profile_scale.py](../out/conversation-picker-lag/profile_scale.py) | 同一份正文在不同规模下：裸 QTextDocument 渲染 vs 真实 QQuickTextEdit 文档渲染。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/profile_sync_breakdown.py](../out/conversation-picker-lag/profile_sync_breakdown.py) | 把一次 §2.8 s 的同步段拆到函数级：取正文 / 解析 / 各渲染器分支 / 搬运 / 滚动 / 发布。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/profile_undo.py](../out/conversation-picker-lag/profile_undo.py) | 对比：撤销栈开关 / edit block 批处理 / 目标文档类型 对渲染耗时的影响。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/profile_variants.py](../out/conversation-picker-lag/profile_variants.py) | 三种 attach 实现的端到端耗时，以及 setDocument 自身是否触发全量重高亮。 | 随对应职责变更维护 |
| [out/conversation-picker-lag/shot-after.png](../out/conversation-picker-lag/shot-after.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/e2e-live/01-model-before.png](../out/e2e-live/01-model-before.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/e2e-live/02-model-after.png](../out/e2e-live/02-model-after.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/e2e-live/02c-ui-send.png](../out/e2e-live/02c-ui-send.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/e2e-live/03-tool-inside.png](../out/e2e-live/03-tool-inside.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/e2e-live/04-tool-outside.png](../out/e2e-live/04-tool-outside.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/e2e-live/05-abort-streaming.png](../out/e2e-live/05-abort-streaming.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/e2e-live/06-abort-just-done.png](../out/e2e-live/06-abort-just-done.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/e2e-live/07-abort-settled.png](../out/e2e-live/07-abort-settled.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/e2e-live/08-reload.png](../out/e2e-live/08-reload.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/e2e-live/logs/abort.log](../out/e2e-live/logs/abort.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/e2e-live/logs/model.log](../out/e2e-live/logs/model.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/e2e-live/logs/reload.log](../out/e2e-live/logs/reload.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/e2e-live/logs/tools.log](../out/e2e-live/logs/tools.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/e2e/01-first-run.png](../out/e2e/01-first-run.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/e2e/02-chat-open.png](../out/e2e/02-chat-open.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/e2e/03-typed.png](../out/e2e/03-typed.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/e2e/04-streaming-3.png](../out/e2e/04-streaming-3.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/e2e/05-settings.png](../out/e2e/05-settings.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/e2e/06-settings-models.png](../out/e2e/06-settings-models.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/e2e/07-provider-detail.png](../out/e2e/07-provider-detail.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/e2e/08-key-set.png](../out/e2e/08-key-set.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/e2e/09-settings-closed.png](../out/e2e/09-settings-closed.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/e2e/13-stream3-10.png](../out/e2e/13-stream3-10.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/e2e/13-stream3-2.png](../out/e2e/13-stream3-2.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-close/REPORT.md](../out/final-close/REPORT.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-close/deva-rerun/delete-confirm-deva.png](../out/final-close/deva-rerun/delete-confirm-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-close/logs/19-line-height-rootcause.log](../out/final-close/logs/19-line-height-rootcause.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-close/logs/20-pytest-full-after.log](../out/final-close/logs/20-pytest-full-after.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-close/logs/21-assertion-mutation-check.log](../out/final-close/logs/21-assertion-mutation-check.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-close/logs/22-menu-geometry.json](../out/final-close/logs/22-menu-geometry.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-close/logs/23-deva-delete-confirm-fixed.log](../out/final-close/logs/23-deva-delete-confirm-fixed.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-close/logs/24-delete-confirm-visual-check.log](../out/final-close/logs/24-delete-confirm-visual-check.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-close/logs/31-extensions-panel-before-after.log](../out/final-close/logs/31-extensions-panel-before-after.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-close/logs/33-criterion1-pairwise.log](../out/final-close/logs/33-criterion1-pairwise.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-close/logs/34-criterion2-search-rows.log](../out/final-close/logs/34-criterion2-search-rows.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-close/logs/35-criterion3-focus-border.log](../out/final-close/logs/35-criterion3-focus-border.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-close/logs/36-page-diff-table-final.txt](../out/final-close/logs/36-page-diff-table-final.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-close/logs/37-page-diff-table-control.txt](../out/final-close/logs/37-page-diff-table-control.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-close/logs/38-qml-18pages-final.log](../out/final-close/logs/38-qml-18pages-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-close/logs/39-deva-18pages-control.log](../out/final-close/logs/39-deva-18pages-control.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-close/logs/40-extensions-page-stderr.log](../out/final-close/logs/40-extensions-page-stderr.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-close/logs/41-quickstart-final.log](../out/final-close/logs/41-quickstart-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-close/logs/42-page-diff-table-quickstart.txt](../out/final-close/logs/42-page-diff-table-quickstart.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-close/quickstart/avatar-48-pop-pair.png](../out/final-close/quickstart/avatar-48-pop-pair.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-close/quickstart/click-after.png](../out/final-close/quickstart/click-after.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-close/quickstart/click-before.png](../out/final-close/quickstart/click-before.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-close/quickstart/desc-ellipsis-pair.png](../out/final-close/quickstart/desc-ellipsis-pair.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-close/quickstart/empty-qml.png](../out/final-close/quickstart/empty-qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-close/quickstart/first-run-qml.png](../out/final-close/quickstart/first-run-qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/REPORT.md](../out/final-closeout/REPORT.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/ci/annotations-linux.json](../out/final-closeout/ci/annotations-linux.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/ci/base-annotations/137841903546.json](../out/final-closeout/ci/base-annotations/137841903546.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/ci/base-annotations/137841903732.json](../out/final-closeout/ci/base-annotations/137841903732.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/ci/base-annotations/137841903742.json](../out/final-closeout/ci/base-annotations/137841903742.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/ci/base-annotations/137841903778.json](../out/final-closeout/ci/base-annotations/137841903778.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/ci/job-linux.err](../out/final-closeout/ci/job-linux.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/ci/job-linux.log](../out/final-closeout/ci/job-linux.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/ci/jobs-4a1a023.json](../out/final-closeout/ci/jobs-4a1a023.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/ci/jobs.err](../out/final-closeout/ci/jobs.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/ci/poll_run.sh](../out/final-closeout/ci/poll_run.sh) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/ci/query-time.txt](../out/final-closeout/ci/query-time.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/ci/runs.err](../out/final-closeout/ci/runs.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/ci/runs.json](../out/final-closeout/ci/runs.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/ci/turn2/annotations/138886265653.json](../out/final-closeout/ci/turn2/annotations/138886265653.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/ci/turn2/annotations/138886266011.json](../out/final-closeout/ci/turn2/annotations/138886266011.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/ci/turn2/annotations/138886266061.json](../out/final-closeout/ci/turn2/annotations/138886266061.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/ci/turn2/annotations/138886266252.json](../out/final-closeout/ci/turn2/annotations/138886266252.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/ci/turn2/annotations/138886266262.json](../out/final-closeout/ci/turn2/annotations/138886266262.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/ci/turn2/annotations/138886266341.json](../out/final-closeout/ci/turn2/annotations/138886266341.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/ci/turn2/jobs.json](../out/final-closeout/ci/turn2/jobs.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/ci/turn2/poll.log](../out/final-closeout/ci/turn2/poll.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/ci/turn2/run.json](../out/final-closeout/ci/turn2/run.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/criteria1.py](../out/final-closeout/criteria1.py) | Criterion 1: chat / long-mid / long-bottom must differ pairwise (md5 + real pixel AE). | 随对应职责变更维护 |
| [out/final-closeout/deva/chat-deva.png](../out/final-closeout/deva/chat-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/chat.err](../out/final-closeout/deva/chat.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/chat.out](../out/final-closeout/deva/chat.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/chat.rc](../out/final-closeout/deva/chat.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/ctx-menu-deva.png](../out/final-closeout/deva/ctx-menu-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/ctx-menu.err](../out/final-closeout/deva/ctx-menu.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/ctx-menu.out](../out/final-closeout/deva/ctx-menu.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/ctx-menu.rc](../out/final-closeout/deva/ctx-menu.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/dark-chat-deva.png](../out/final-closeout/deva/dark-chat-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/dark-chat.err](../out/final-closeout/deva/dark-chat.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/dark-chat.out](../out/final-closeout/deva/dark-chat.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/dark-chat.rc](../out/final-closeout/deva/dark-chat.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/delete-confirm-deva.png](../out/final-closeout/deva/delete-confirm-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/delete-confirm.err](../out/final-closeout/deva/delete-confirm.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/delete-confirm.out](../out/final-closeout/deva/delete-confirm.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/delete-confirm.rc](../out/final-closeout/deva/delete-confirm.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/empty-deva.png](../out/final-closeout/deva/empty-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/empty.err](../out/final-closeout/deva/empty.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/empty.out](../out/final-closeout/deva/empty.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/empty.rc](../out/final-closeout/deva/empty.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/first-run-deva.png](../out/final-closeout/deva/first-run-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/first-run.err](../out/final-closeout/deva/first-run.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/first-run.out](../out/final-closeout/deva/first-run.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/first-run.rc](../out/final-closeout/deva/first-run.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/focus-composer-deva.png](../out/final-closeout/deva/focus-composer-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/focus-composer.err](../out/final-closeout/deva/focus-composer.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/focus-composer.out](../out/final-closeout/deva/focus-composer.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/focus-composer.rc](../out/final-closeout/deva/focus-composer.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/hover-thread-deva.png](../out/final-closeout/deva/hover-thread-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/hover-thread.err](../out/final-closeout/deva/hover-thread.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/hover-thread.out](../out/final-closeout/deva/hover-thread.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/hover-thread.rc](../out/final-closeout/deva/hover-thread.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/long-bottom-deva.png](../out/final-closeout/deva/long-bottom-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/long-bottom.err](../out/final-closeout/deva/long-bottom.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/long-bottom.out](../out/final-closeout/deva/long-bottom.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/long-bottom.rc](../out/final-closeout/deva/long-bottom.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/long-mid-deva.png](../out/final-closeout/deva/long-mid-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/long-mid.err](../out/final-closeout/deva/long-mid.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/long-mid.out](../out/final-closeout/deva/long-mid.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/long-mid.rc](../out/final-closeout/deva/long-mid.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/model-picker-deva.png](../out/final-closeout/deva/model-picker-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/model-picker.err](../out/final-closeout/deva/model-picker.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/model-picker.out](../out/final-closeout/deva/model-picker.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/model-picker.rc](../out/final-closeout/deva/model-picker.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/search-none-deva.png](../out/final-closeout/deva/search-none-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/search-none.err](../out/final-closeout/deva/search-none.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/search-none.out](../out/final-closeout/deva/search-none.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/search-none.rc](../out/final-closeout/deva/search-none.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/search-open-deva.png](../out/final-closeout/deva/search-open-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/search-open.err](../out/final-closeout/deva/search-open.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/search-open.out](../out/final-closeout/deva/search-open.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/search-open.rc](../out/final-closeout/deva/search-open.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/search-results-deva.png](../out/final-closeout/deva/search-results-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/search-results.err](../out/final-closeout/deva/search-results.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/search-results.out](../out/final-closeout/deva/search-results.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/search-results.rc](../out/final-closeout/deva/search-results.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/settings-about-deva.png](../out/final-closeout/deva/settings-about-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/settings-about.err](../out/final-closeout/deva/settings-about.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/settings-about.out](../out/final-closeout/deva/settings-about.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/settings-about.rc](../out/final-closeout/deva/settings-about.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/settings-extensions-deva.png](../out/final-closeout/deva/settings-extensions-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/settings-extensions.err](../out/final-closeout/deva/settings-extensions.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/settings-extensions.out](../out/final-closeout/deva/settings-extensions.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/settings-extensions.rc](../out/final-closeout/deva/settings-extensions.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/settings-general-deva.png](../out/final-closeout/deva/settings-general-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/settings-general.err](../out/final-closeout/deva/settings-general.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/settings-general.out](../out/final-closeout/deva/settings-general.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/settings-general.rc](../out/final-closeout/deva/settings-general.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/settings-models-deva.png](../out/final-closeout/deva/settings-models-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/settings-models.err](../out/final-closeout/deva/settings-models.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/settings-models.out](../out/final-closeout/deva/settings-models.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/deva/settings-models.rc](../out/final-closeout/deva/settings-models.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/j/chat-lastrow-border0.png](../out/final-closeout/j/chat-lastrow-border0.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/j/chat-tableborder0.png](../out/final-closeout/j/chat-tableborder0.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/logs/00-config.log](../out/final-closeout/logs/00-config.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/logs/00-fixture.log](../out/final-closeout/logs/00-fixture.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/logs/00-inventory.log](../out/final-closeout/logs/00-inventory.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/logs/A-broken-image-no-cjk-fonts.log](../out/final-closeout/logs/A-broken-image-no-cjk-fonts.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/logs/A-broken-image-with-cjk-fonts.log](../out/final-closeout/logs/A-broken-image-with-cjk-fonts.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/logs/J-broken-image-macos-tolerance.log](../out/final-closeout/logs/J-broken-image-macos-tolerance.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/logs/J-experiments.log](../out/final-closeout/logs/J-experiments.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/logs/J-final-metrics.log](../out/final-closeout/logs/J-final-metrics.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/logs/J-overlay-target-tests.log](../out/final-closeout/logs/J-overlay-target-tests.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/logs/J-overlay-test.log](../out/final-closeout/logs/J-overlay-test.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/logs/J-qml-18pages.log](../out/final-closeout/logs/J-qml-18pages.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/logs/J-rowheight-sweep.log](../out/final-closeout/logs/J-rowheight-sweep.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/logs/criterion1.log](../out/final-closeout/logs/criterion1.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/logs/deva-18pages.log](../out/final-closeout/logs/deva-18pages.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/logs/deva-18pages.rc](../out/final-closeout/logs/deva-18pages.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/logs/hard-clicks.log](../out/final-closeout/logs/hard-clicks.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/logs/hard-probe.log](../out/final-closeout/logs/hard-probe.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/logs/page-diff18.log](../out/final-closeout/logs/page-diff18.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/logs/pytest-A-named.log](../out/final-closeout/logs/pytest-A-named.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/logs/pytest-A-named.rc](../out/final-closeout/logs/pytest-A-named.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/logs/pytest-full-4a1a023.log](../out/final-closeout/logs/pytest-full-4a1a023.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/logs/pytest-full-4a1a023.rc](../out/final-closeout/logs/pytest-full-4a1a023.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/logs/pytest-full-final.log](../out/final-closeout/logs/pytest-full-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/logs/pytest-full-final.rc](../out/final-closeout/logs/pytest-full-final.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/logs/pytest-settings-models.log](../out/final-closeout/logs/pytest-settings-models.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/logs/pytest-ui-controls.log](../out/final-closeout/logs/pytest-ui-controls.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/logs/qml-18pages.log](../out/final-closeout/logs/qml-18pages.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/logs/qml-18pages.rc](../out/final-closeout/logs/qml-18pages.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/logs/tables.md](../out/final-closeout/logs/tables.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/measure_table.py](../out/final-closeout/measure_table.py) | Measure the markdown table's horizontal borders in a 1280x820 page shot. | 随对应职责变更维护 |
| [out/final-closeout/qml-j/chat.png](../out/final-closeout/qml-j/chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml-j/dark-chat.png](../out/final-closeout/qml-j/dark-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml-j/search-none.png](../out/final-closeout/qml-j/search-none.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/chat.err](../out/final-closeout/qml/chat.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/chat.out](../out/final-closeout/qml/chat.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/chat.png](../out/final-closeout/qml/chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/chat.rc](../out/final-closeout/qml/chat.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/ctx-menu.err](../out/final-closeout/qml/ctx-menu.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/ctx-menu.out](../out/final-closeout/qml/ctx-menu.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/ctx-menu.png](../out/final-closeout/qml/ctx-menu.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/ctx-menu.rc](../out/final-closeout/qml/ctx-menu.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/dark-chat.err](../out/final-closeout/qml/dark-chat.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/dark-chat.out](../out/final-closeout/qml/dark-chat.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/dark-chat.png](../out/final-closeout/qml/dark-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/dark-chat.rc](../out/final-closeout/qml/dark-chat.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/delete-confirm.err](../out/final-closeout/qml/delete-confirm.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/delete-confirm.out](../out/final-closeout/qml/delete-confirm.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/delete-confirm.png](../out/final-closeout/qml/delete-confirm.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/delete-confirm.rc](../out/final-closeout/qml/delete-confirm.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/empty.err](../out/final-closeout/qml/empty.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/empty.out](../out/final-closeout/qml/empty.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/empty.png](../out/final-closeout/qml/empty.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/empty.rc](../out/final-closeout/qml/empty.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/first-run.err](../out/final-closeout/qml/first-run.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/first-run.out](../out/final-closeout/qml/first-run.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/first-run.png](../out/final-closeout/qml/first-run.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/first-run.rc](../out/final-closeout/qml/first-run.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/focus-composer.err](../out/final-closeout/qml/focus-composer.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/focus-composer.out](../out/final-closeout/qml/focus-composer.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/focus-composer.png](../out/final-closeout/qml/focus-composer.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/focus-composer.rc](../out/final-closeout/qml/focus-composer.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/hover-thread.err](../out/final-closeout/qml/hover-thread.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/hover-thread.out](../out/final-closeout/qml/hover-thread.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/hover-thread.png](../out/final-closeout/qml/hover-thread.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/hover-thread.rc](../out/final-closeout/qml/hover-thread.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/long-bottom.err](../out/final-closeout/qml/long-bottom.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/long-bottom.out](../out/final-closeout/qml/long-bottom.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/long-bottom.png](../out/final-closeout/qml/long-bottom.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/long-bottom.rc](../out/final-closeout/qml/long-bottom.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/long-mid.err](../out/final-closeout/qml/long-mid.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/long-mid.out](../out/final-closeout/qml/long-mid.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/long-mid.png](../out/final-closeout/qml/long-mid.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/long-mid.rc](../out/final-closeout/qml/long-mid.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/model-picker.err](../out/final-closeout/qml/model-picker.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/model-picker.out](../out/final-closeout/qml/model-picker.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/model-picker.png](../out/final-closeout/qml/model-picker.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/model-picker.rc](../out/final-closeout/qml/model-picker.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/search-none.err](../out/final-closeout/qml/search-none.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/search-none.out](../out/final-closeout/qml/search-none.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/search-none.png](../out/final-closeout/qml/search-none.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/search-none.rc](../out/final-closeout/qml/search-none.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/search-open.err](../out/final-closeout/qml/search-open.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/search-open.out](../out/final-closeout/qml/search-open.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/search-open.png](../out/final-closeout/qml/search-open.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/search-open.rc](../out/final-closeout/qml/search-open.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/search-results.err](../out/final-closeout/qml/search-results.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/search-results.out](../out/final-closeout/qml/search-results.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/search-results.png](../out/final-closeout/qml/search-results.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/search-results.rc](../out/final-closeout/qml/search-results.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/settings-about.err](../out/final-closeout/qml/settings-about.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/settings-about.out](../out/final-closeout/qml/settings-about.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/settings-about.png](../out/final-closeout/qml/settings-about.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/settings-about.rc](../out/final-closeout/qml/settings-about.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/settings-extensions.err](../out/final-closeout/qml/settings-extensions.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/settings-extensions.out](../out/final-closeout/qml/settings-extensions.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/settings-extensions.png](../out/final-closeout/qml/settings-extensions.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/settings-extensions.rc](../out/final-closeout/qml/settings-extensions.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/settings-general.err](../out/final-closeout/qml/settings-general.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/settings-general.out](../out/final-closeout/qml/settings-general.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/settings-general.png](../out/final-closeout/qml/settings-general.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/settings-general.rc](../out/final-closeout/qml/settings-general.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/settings-models.err](../out/final-closeout/qml/settings-models.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/settings-models.out](../out/final-closeout/qml/settings-models.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/settings-models.png](../out/final-closeout/qml/settings-models.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/qml/settings-models.rc](../out/final-closeout/qml/settings-models.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-closeout/run_deva.sh](../out/final-closeout/run_deva.sh) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/a-initial-diff.log](../out/final-parity/a-initial-diff.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/b-after-diff.log](../out/final-parity/b-after-diff.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/b-after/chat.log](../out/final-parity/b-after/chat.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/b-after/chat.png](../out/final-parity/b-after/chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/b-before-diff.log](../out/final-parity/b-before-diff.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/b-before/chat.log](../out/final-parity/b-before/chat.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/b-before/chat.png](../out/final-parity/b-before/chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/b-font-file.log](../out/final-parity/b-font-file.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/b-push.log](../out/final-parity/b-push.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/b-push.rc](../out/final-parity/b-push.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/b-remote.log](../out/final-parity/b-remote.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/b-tests.log](../out/final-parity/b-tests.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/b-tests.rc](../out/final-parity/b-tests.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/c-after-diff.log](../out/final-parity/c-after-diff.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/c-after-long.log](../out/final-parity/c-after-long.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/c-after/long-mid.png](../out/final-parity/c-after/long-mid.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/c-push.log](../out/final-parity/c-push.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/c-push.rc](../out/final-parity/c-push.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/c-remote.log](../out/final-parity/c-remote.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/c-samples.log](../out/final-parity/c-samples.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/c-tests.log](../out/final-parity/c-tests.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/c-tests.rc](../out/final-parity/c-tests.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/capture-product-head.log](../out/final-parity/capture-product-head.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/check-fonts.log](../out/final-parity/check-fonts.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/ci-api.err](../out/final-parity/ci-api.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/ci-api.json](../out/final-parity/ci-api.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/ci-api.rc](../out/final-parity/ci-api.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/ci-latest-summary.log](../out/final-parity/ci-latest-summary.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/ci-latest.err](../out/final-parity/ci-latest.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/ci-latest.json](../out/final-parity/ci-latest.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/ci-latest.rc](../out/final-parity/ci-latest.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/ci-runs.err](../out/final-parity/ci-runs.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/ci-runs.json](../out/final-parity/ci-runs.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/ci-runs.rc](../out/final-parity/ci-runs.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/config-negative.log](../out/final-parity/config-negative.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/config-negative.rc](../out/final-parity/config-negative.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/d-push.log](../out/final-parity/d-push.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/d-push.rc](../out/final-parity/d-push.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/d-remote.log](../out/final-parity/d-remote.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/dark-config-fix.log](../out/final-parity/dark-config-fix.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/delete-click-evidence.log](../out/final-parity/delete-click-evidence.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva-all.log](../out/final-parity/deva-all.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva-all.rc](../out/final-parity/deva-all.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva-font-stack.log](../out/final-parity/deva-font-stack.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva-thread-css.log](../out/final-parity/deva-thread-css.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva-thread.json](../out/final-parity/deva-thread.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva-thread.log](../out/final-parity/deva-thread.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/chat-deva.png](../out/final-parity/deva/chat-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/chat.err](../out/final-parity/deva/chat.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/chat.out](../out/final-parity/deva/chat.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/chat.rc](../out/final-parity/deva/chat.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/ctx-menu-deva.png](../out/final-parity/deva/ctx-menu-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/ctx-menu.err](../out/final-parity/deva/ctx-menu.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/ctx-menu.out](../out/final-parity/deva/ctx-menu.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/ctx-menu.rc](../out/final-parity/deva/ctx-menu.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/dark-chat-deva.png](../out/final-parity/deva/dark-chat-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/dark-chat.err](../out/final-parity/deva/dark-chat.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/dark-chat.out](../out/final-parity/deva/dark-chat.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/dark-chat.rc](../out/final-parity/deva/dark-chat.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/delete-confirm-deva.png](../out/final-parity/deva/delete-confirm-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/delete-confirm.err](../out/final-parity/deva/delete-confirm.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/delete-confirm.out](../out/final-parity/deva/delete-confirm.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/delete-confirm.rc](../out/final-parity/deva/delete-confirm.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/empty-deva.png](../out/final-parity/deva/empty-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/empty.err](../out/final-parity/deva/empty.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/empty.out](../out/final-parity/deva/empty.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/empty.rc](../out/final-parity/deva/empty.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/first-run-deva.png](../out/final-parity/deva/first-run-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/first-run.err](../out/final-parity/deva/first-run.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/first-run.out](../out/final-parity/deva/first-run.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/first-run.rc](../out/final-parity/deva/first-run.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/focus-composer-deva.png](../out/final-parity/deva/focus-composer-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/focus-composer.err](../out/final-parity/deva/focus-composer.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/focus-composer.out](../out/final-parity/deva/focus-composer.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/focus-composer.rc](../out/final-parity/deva/focus-composer.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/hover-thread-deva.png](../out/final-parity/deva/hover-thread-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/hover-thread.err](../out/final-parity/deva/hover-thread.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/hover-thread.out](../out/final-parity/deva/hover-thread.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/hover-thread.rc](../out/final-parity/deva/hover-thread.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/long-bottom-deva.png](../out/final-parity/deva/long-bottom-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/long-bottom.err](../out/final-parity/deva/long-bottom.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/long-bottom.out](../out/final-parity/deva/long-bottom.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/long-bottom.rc](../out/final-parity/deva/long-bottom.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/long-mid-deva.png](../out/final-parity/deva/long-mid-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/long-mid.err](../out/final-parity/deva/long-mid.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/long-mid.out](../out/final-parity/deva/long-mid.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/long-mid.rc](../out/final-parity/deva/long-mid.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/model-picker-deva.png](../out/final-parity/deva/model-picker-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/model-picker.err](../out/final-parity/deva/model-picker.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/model-picker.out](../out/final-parity/deva/model-picker.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/model-picker.rc](../out/final-parity/deva/model-picker.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/search-none-deva.png](../out/final-parity/deva/search-none-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/search-none.err](../out/final-parity/deva/search-none.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/search-none.out](../out/final-parity/deva/search-none.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/search-none.rc](../out/final-parity/deva/search-none.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/search-open-deva.png](../out/final-parity/deva/search-open-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/search-open.err](../out/final-parity/deva/search-open.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/search-open.out](../out/final-parity/deva/search-open.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/search-open.rc](../out/final-parity/deva/search-open.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/search-results-deva.png](../out/final-parity/deva/search-results-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/search-results.err](../out/final-parity/deva/search-results.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/search-results.out](../out/final-parity/deva/search-results.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/search-results.rc](../out/final-parity/deva/search-results.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/settings-about-deva.png](../out/final-parity/deva/settings-about-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/settings-about.err](../out/final-parity/deva/settings-about.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/settings-about.out](../out/final-parity/deva/settings-about.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/settings-about.rc](../out/final-parity/deva/settings-about.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/settings-extensions-deva.png](../out/final-parity/deva/settings-extensions-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/settings-extensions.err](../out/final-parity/deva/settings-extensions.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/settings-extensions.out](../out/final-parity/deva/settings-extensions.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/settings-extensions.rc](../out/final-parity/deva/settings-extensions.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/settings-general-deva.png](../out/final-parity/deva/settings-general-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/settings-general.err](../out/final-parity/deva/settings-general.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/settings-general.out](../out/final-parity/deva/settings-general.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/settings-general.rc](../out/final-parity/deva/settings-general.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/settings-models-deva.png](../out/final-parity/deva/settings-models-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/settings-models.err](../out/final-parity/deva/settings-models.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/settings-models.out](../out/final-parity/deva/settings-models.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva/settings-models.rc](../out/final-parity/deva/settings-models.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva_scale_probe.mjs](../out/final-parity/deva_scale_probe.mjs) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/deva_thread_probe.mjs](../out/final-parity/deva_thread_probe.mjs) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/emoji-after/glyphs.json](../out/final-parity/emoji-after/glyphs.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/emoji-after/glyphs.png](../out/final-parity/emoji-after/glyphs.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/emoji-before/glyphs.json](../out/final-parity/emoji-before/glyphs.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/emoji-before/glyphs.png](../out/final-parity/emoji-before/glyphs.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/emoji-fonts.log](../out/final-parity/emoji-fonts.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/emoji-pixel-after.log](../out/final-parity/emoji-pixel-after.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/emoji-pixel-before.log](../out/final-parity/emoji-pixel-before.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/emoji_probe.py](../out/final-parity/emoji_probe.py) | 代码模块 emoji_probe | 随对应职责变更维护 |
| [out/final-parity/final-regions.log](../out/final-parity/final-regions.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/full.log](../out/final-parity/full.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/full.rc](../out/final-parity/full.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/hard-clicks.log](../out/final-parity/hard-clicks.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/hard-clicks.rc](../out/final-parity/hard-clicks.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/hard-probe.log](../out/final-parity/hard-probe.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/hard-probe.rc](../out/final-parity/hard-probe.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/hard_probe.py](../out/final-parity/hard_probe.py) | 代码模块 hard_probe | 随对应职责变更维护 |
| [out/final-parity/modal-analysis-summary.log](../out/final-parity/modal-analysis-summary.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/modal-analysis.err](../out/final-parity/modal-analysis.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/modal-analysis.json](../out/final-parity/modal-analysis.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/modal-regions-summary.log](../out/final-parity/modal-regions-summary.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/modal-regions.json](../out/final-parity/modal-regions.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/modal_probe.py](../out/final-parity/modal_probe.py) | Separate modal interior high deltas from flat fills and nearby edge matches. | 随对应职责变更维护 |
| [out/final-parity/modal_regions.py](../out/final-parity/modal_regions.py) | 代码模块 modal_regions | 随对应职责变更维护 |
| [out/final-parity/page-diff18.log](../out/final-parity/page-diff18.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/page-diff18.rc](../out/final-parity/page-diff18.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/page-table.md](../out/final-parity/page-table.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/png-manifest.json](../out/final-parity/png-manifest.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/product-hashes.json](../out/final-parity/product-hashes.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml-all.log](../out/final-parity/qml-all.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml-all.rc](../out/final-parity/qml-all.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/chat.err](../out/final-parity/qml/chat.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/chat.out](../out/final-parity/qml/chat.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/chat.png](../out/final-parity/qml/chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/chat.rc](../out/final-parity/qml/chat.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/ctx-menu.err](../out/final-parity/qml/ctx-menu.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/ctx-menu.out](../out/final-parity/qml/ctx-menu.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/ctx-menu.png](../out/final-parity/qml/ctx-menu.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/ctx-menu.rc](../out/final-parity/qml/ctx-menu.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/dark-chat.err](../out/final-parity/qml/dark-chat.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/dark-chat.out](../out/final-parity/qml/dark-chat.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/dark-chat.png](../out/final-parity/qml/dark-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/dark-chat.rc](../out/final-parity/qml/dark-chat.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/delete-confirm.err](../out/final-parity/qml/delete-confirm.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/delete-confirm.out](../out/final-parity/qml/delete-confirm.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/delete-confirm.png](../out/final-parity/qml/delete-confirm.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/delete-confirm.rc](../out/final-parity/qml/delete-confirm.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/empty.err](../out/final-parity/qml/empty.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/empty.out](../out/final-parity/qml/empty.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/empty.png](../out/final-parity/qml/empty.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/empty.rc](../out/final-parity/qml/empty.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/first-run.err](../out/final-parity/qml/first-run.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/first-run.out](../out/final-parity/qml/first-run.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/first-run.png](../out/final-parity/qml/first-run.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/first-run.rc](../out/final-parity/qml/first-run.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/focus-composer.err](../out/final-parity/qml/focus-composer.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/focus-composer.out](../out/final-parity/qml/focus-composer.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/focus-composer.png](../out/final-parity/qml/focus-composer.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/focus-composer.rc](../out/final-parity/qml/focus-composer.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/hover-thread.err](../out/final-parity/qml/hover-thread.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/hover-thread.out](../out/final-parity/qml/hover-thread.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/hover-thread.png](../out/final-parity/qml/hover-thread.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/hover-thread.rc](../out/final-parity/qml/hover-thread.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/long-bottom.err](../out/final-parity/qml/long-bottom.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/long-bottom.out](../out/final-parity/qml/long-bottom.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/long-bottom.png](../out/final-parity/qml/long-bottom.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/long-bottom.rc](../out/final-parity/qml/long-bottom.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/long-mid.err](../out/final-parity/qml/long-mid.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/long-mid.out](../out/final-parity/qml/long-mid.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/long-mid.png](../out/final-parity/qml/long-mid.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/long-mid.rc](../out/final-parity/qml/long-mid.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/model-picker.err](../out/final-parity/qml/model-picker.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/model-picker.out](../out/final-parity/qml/model-picker.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/model-picker.png](../out/final-parity/qml/model-picker.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/model-picker.rc](../out/final-parity/qml/model-picker.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/search-none.err](../out/final-parity/qml/search-none.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/search-none.out](../out/final-parity/qml/search-none.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/search-none.png](../out/final-parity/qml/search-none.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/search-none.rc](../out/final-parity/qml/search-none.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/search-open.err](../out/final-parity/qml/search-open.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/search-open.out](../out/final-parity/qml/search-open.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/search-open.png](../out/final-parity/qml/search-open.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/search-open.rc](../out/final-parity/qml/search-open.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/search-results.err](../out/final-parity/qml/search-results.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/search-results.out](../out/final-parity/qml/search-results.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/search-results.png](../out/final-parity/qml/search-results.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/search-results.rc](../out/final-parity/qml/search-results.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/settings-about.err](../out/final-parity/qml/settings-about.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/settings-about.out](../out/final-parity/qml/settings-about.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/settings-about.png](../out/final-parity/qml/settings-about.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/settings-about.rc](../out/final-parity/qml/settings-about.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/settings-extensions.err](../out/final-parity/qml/settings-extensions.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/settings-extensions.out](../out/final-parity/qml/settings-extensions.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/settings-extensions.png](../out/final-parity/qml/settings-extensions.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/settings-extensions.rc](../out/final-parity/qml/settings-extensions.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/settings-general.err](../out/final-parity/qml/settings-general.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/settings-general.out](../out/final-parity/qml/settings-general.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/settings-general.png](../out/final-parity/qml/settings-general.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/settings-general.rc](../out/final-parity/qml/settings-general.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/settings-models.err](../out/final-parity/qml/settings-models.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/settings-models.out](../out/final-parity/qml/settings-models.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/settings-models.png](../out/final-parity/qml/settings-models.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/qml/settings-models.rc](../out/final-parity/qml/settings-models.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/region-results.json](../out/final-parity/region-results.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/regions.log](../out/final-parity/regions.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/regions.py](../out/final-parity/regions.py) | 代码模块 regions | 随对应职责变更维护 |
| [out/final-parity/scale-compare.log](../out/final-parity/scale-compare.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/scale/deva-chat-1.json](../out/final-parity/scale/deva-chat-1.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/scale/deva-chat-1.log](../out/final-parity/scale/deva-chat-1.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/scale/deva-chat-1.png](../out/final-parity/scale/deva-chat-1.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/scale/deva-chat-1.rc](../out/final-parity/scale/deva-chat-1.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/scale/deva-chat-2.json](../out/final-parity/scale/deva-chat-2.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/scale/deva-chat-2.log](../out/final-parity/scale/deva-chat-2.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/scale/deva-chat-2.png](../out/final-parity/scale/deva-chat-2.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/scale/deva-chat-2.rc](../out/final-parity/scale/deva-chat-2.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/scale/deva-empty-1.json](../out/final-parity/scale/deva-empty-1.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/scale/deva-empty-1.log](../out/final-parity/scale/deva-empty-1.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/scale/deva-empty-1.png](../out/final-parity/scale/deva-empty-1.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/scale/deva-empty-1.rc](../out/final-parity/scale/deva-empty-1.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/scale/deva-empty-2.json](../out/final-parity/scale/deva-empty-2.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/scale/deva-empty-2.log](../out/final-parity/scale/deva-empty-2.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/scale/deva-empty-2.png](../out/final-parity/scale/deva-empty-2.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/scale/deva-empty-2.rc](../out/final-parity/scale/deva-empty-2.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/scale/qml-chat-2.log](../out/final-parity/scale/qml-chat-2.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/scale/qml-chat-2.png](../out/final-parity/scale/qml-chat-2.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/scale/qml-chat-2.rc](../out/final-parity/scale/qml-chat-2.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/scale/qml-empty-2.log](../out/final-parity/scale/qml-empty-2.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/scale/qml-empty-2.png](../out/final-parity/scale/qml-empty-2.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/scale/qml-empty-2.rc](../out/final-parity/scale/qml-empty-2.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/scale_compare.py](../out/final-parity/scale_compare.py) | 代码模块 scale_compare | 随对应职责变更维护 |
| [out/final-parity/scripts-syntax.log](../out/final-parity/scripts-syntax.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/start-head.log](../out/final-parity/start-head.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/start-remote.log](../out/final-parity/start-remote.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/start-status.log](../out/final-parity/start-status.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/summarize.py](../out/final-parity/summarize.py) | 代码模块 summarize | 随对应职责变更维护 |
| [out/final-parity/summary.log](../out/final-parity/summary.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/final-parity/thread-dom-summary.log](../out/final-parity/thread-dom-summary.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/REPORT.md](../out/frameless/REPORT.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/accepted-app.log](../out/frameless/accepted-app.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/accepted-wid.log](../out/frameless/accepted-wid.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/accepted-wm-actions.log](../out/frameless/accepted-wm-actions.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/accepted-xcb.log](../out/frameless/accepted-xcb.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/accepted-xcb.rc](../out/frameless/accepted-xcb.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/after-app.log](../out/frameless/after-app.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/after-chat.log](../out/frameless/after-chat.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/after-chat.png](../out/frameless/after-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/after-desktop.png](../out/frameless/after-desktop.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/after-settings-general.log](../out/frameless/after-settings-general.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/after-settings-general.png](../out/frameless/after-settings-general.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/after-wid.log](../out/frameless/after-wid.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/after-xprop.log](../out/frameless/after-xprop.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/after-xwininfo.log](../out/frameless/after-xwininfo.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/apt-update.log](../out/frameless/apt-update.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/baseline-log.txt](../out/frameless/baseline-log.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/baseline-status.log](../out/frameless/baseline-status.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/before-app.log](../out/frameless/before-app.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/before-capture.log](../out/frameless/before-capture.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/before-chat.log](../out/frameless/before-chat.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/before-chat.png](../out/frameless/before-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/before-desktop.png](../out/frameless/before-desktop.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/before-settings-general.log](../out/frameless/before-settings-general.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/before-settings-general.png](../out/frameless/before-settings-general.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/before-wid.log](../out/frameless/before-wid.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/before-xprop.log](../out/frameless/before-xprop.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/before-xwininfo.log](../out/frameless/before-xwininfo.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/bridge-locations.log](../out/frameless/bridge-locations.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/change-stat.log](../out/frameless/change-stat.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/cleanup-window.log](../out/frameless/cleanup-window.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/commands.sh](../out/frameless/commands.sh) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/controlled-after-chat.log](../out/frameless/controlled-after-chat.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/controlled-after-chat.png](../out/frameless/controlled-after-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/controlled-after-settings-general.log](../out/frameless/controlled-after-settings-general.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/controlled-after-settings-general.png](../out/frameless/controlled-after-settings-general.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/controlled-before-chat.log](../out/frameless/controlled-before-chat.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/controlled-before-chat.png](../out/frameless/controlled-before-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/controlled-before-settings-general.log](../out/frameless/controlled-before-settings-general.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/controlled-before-settings-general.png](../out/frameless/controlled-before-settings-general.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/controlled-pixels.log](../out/frameless/controlled-pixels.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/controls-test.log](../out/frameless/controls-test.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/deva-doubleclick.log](../out/frameless/deva-doubleclick.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/deva-drag.log](../out/frameless/deva-drag.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/diff-check.log](../out/frameless/diff-check.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/diff-numstat.log](../out/frameless/diff-numstat.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/download.log](../out/frameless/download.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/download2.log](../out/frameless/download2.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/download3.log](../out/frameless/download3.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/download4.log](../out/frameless/download4.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/download5.log](../out/frameless/download5.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/download6.log](../out/frameless/download6.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/download7.log](../out/frameless/download7.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/environment.log](../out/frameless/environment.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/final-app.log](../out/frameless/final-app.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/final-locations.log](../out/frameless/final-locations.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/final-openbox.log](../out/frameless/final-openbox.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/final-regression.log](../out/frameless/final-regression.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/final-regression.rc](../out/frameless/final-regression.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/final-wid.log](../out/frameless/final-wid.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/final-wm-actions.log](../out/frameless/final-wm-actions.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/final-xvfb.log](../out/frameless/final-xvfb.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/fix-regression.log](../out/frameless/fix-regression.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/fixture.log](../out/frameless/fixture.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/fixtures.log](../out/frameless/fixtures.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/hit-final.log](../out/frameless/hit-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/implementation.diff](../out/frameless/implementation.diff) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/input-debug.log](../out/frameless/input-debug.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/ldd.log](../out/frameless/ldd.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/ldd2.log](../out/frameless/ldd2.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/ldd3.log](../out/frameless/ldd3.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/openbox.log](../out/frameless/openbox.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/packages.log](../out/frameless/packages.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/pixels.log](../out/frameless/pixels.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/qml-locations.log](../out/frameless/qml-locations.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/qml-regression.log](../out/frameless/qml-regression.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/tools.log](../out/frameless/tools.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/verified-app.log](../out/frameless/verified-app.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/verified-wid.log](../out/frameless/verified-wid.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/verified-wm-actions.log](../out/frameless/verified-wm-actions.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/wm-actions.log](../out/frameless/wm-actions.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/wm-actions.rc](../out/frameless/wm-actions.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/wm-results.json](../out/frameless/wm-results.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/working-status.log](../out/frameless/working-status.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/xcb-tests-final.log](../out/frameless/xcb-tests-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/xcb-tests-verified.log](../out/frameless/xcb-tests-verified.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/xcb-tests.log](../out/frameless/xcb-tests.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/frameless/xvfb.log](../out/frameless/xvfb.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/REPORT.md](../out/i18n/REPORT.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/audit.txt](../out/i18n/audit.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/baseline-counts.txt](../out/i18n/baseline-counts.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/baseline-inventory.txt](../out/i18n/baseline-inventory.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/baseline-python-candidates.json](../out/i18n/baseline-python-candidates.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/bindings.json](../out/i18n/bindings.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/check-deva.cjs](../out/i18n/check-deva.cjs) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/PROGRESS.md](../out/i18n/close/PROGRESS.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/STATUS.md](../out/i18n/close/STATUS.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/build-zh-help.txt](../out/i18n/close/build-zh-help.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/cli-en-0.txt](../out/i18n/close/cli-en-0.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/cli-en-1.txt](../out/i18n/close/cli-en-1.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/cli-en-2.txt](../out/i18n/close/cli-en-2.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/cli-en-3.txt](../out/i18n/close/cli-en-3.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/cli-en-4.txt](../out/i18n/close/cli-en-4.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/cli-en-5.txt](../out/i18n/close/cli-en-5.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/cli-en-6.txt](../out/i18n/close/cli-en-6.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/cli-results.json](../out/i18n/close/cli-results.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/cli-surfaces.txt](../out/i18n/close/cli-surfaces.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/cli-verification.py](../out/i18n/close/cli-verification.py) | 代码模块 cli-verification | 随对应职责变更维护 |
| [out/i18n/close/cli-zh-CN-0.txt](../out/i18n/close/cli-zh-CN-0.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/cli-zh-CN-1.txt](../out/i18n/close/cli-zh-CN-1.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/cli-zh-CN-2.txt](../out/i18n/close/cli-zh-CN-2.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/cli-zh-CN-3.txt](../out/i18n/close/cli-zh-CN-3.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/cli-zh-CN-4.txt](../out/i18n/close/cli-zh-CN-4.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/cli-zh-CN-5.txt](../out/i18n/close/cli-zh-CN-5.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/cli-zh-CN-6.txt](../out/i18n/close/cli-zh-CN-6.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/coverage.txt](../out/i18n/close/coverage.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/display-before.json](../out/i18n/close/display-before.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/en-dark-shots-final.txt](../out/i18n/close/en-dark-shots-final.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/en-dark-shots.txt](../out/i18n/close/en-dark-shots.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/en-dark/01-chat.png](../out/i18n/close/en-dark/01-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/en-dark/02-settings-list.png](../out/i18n/close/en-dark/02-settings-list.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/en-dark/03-settings-provider.png](../out/i18n/close/en-dark/03-settings-provider.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/en-dark/04-tool-card-and-todo.png](../out/i18n/close/en-dark/04-tool-card-and-todo.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/en-dark/05-todo-expanded.png](../out/i18n/close/en-dark/05-todo-expanded.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/en-shots-final.txt](../out/i18n/close/en-shots-final.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/en-shots.exit](../out/i18n/close/en-shots.exit) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/en-shots.txt](../out/i18n/close/en-shots.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/en/01-chat.png](../out/i18n/close/en/01-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/en/02-settings-list.png](../out/i18n/close/en/02-settings-list.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/en/03-settings-provider.png](../out/i18n/close/en/03-settings-provider.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/en/04-tool-card-and-todo.png](../out/i18n/close/en/04-tool-card-and-todo.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/en/05-todo-expanded.png](../out/i18n/close/en/05-todo-expanded.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/excluded-candidates.json](../out/i18n/close/excluded-candidates.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/extra-before.json](../out/i18n/close/extra-before.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/extra-migrated.json](../out/i18n/close/extra-migrated.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/failure-check.txt](../out/i18n/close/failure-check.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/failure-check2.txt](../out/i18n/close/failure-check2.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/failure-check3.txt](../out/i18n/close/failure-check3.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/failure-check4.txt](../out/i18n/close/failure-check4.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/final-inspection.txt](../out/i18n/close/final-inspection.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/focused.exit](../out/i18n/close/focused.exit) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/focused.txt](../out/i18n/close/focused.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/focused2.exit](../out/i18n/close/focused2.exit) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/focused2.txt](../out/i18n/close/focused2.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/full-tests.txt](../out/i18n/close/full-tests.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/interpolation-check.json](../out/i18n/close/interpolation-check.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/legacy-test.exit](../out/i18n/close/legacy-test.exit) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/legacy-test.txt](../out/i18n/close/legacy-test.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/mapping.json](../out/i18n/close/mapping.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/mapping.md](../out/i18n/close/mapping.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/migrated.json](../out/i18n/close/migrated.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/migration-before.json](../out/i18n/close/migration-before.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/pytest-final.exit](../out/i18n/close/pytest-final.exit) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/pytest-final.txt](../out/i18n/close/pytest-final.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/pytest-first.txt](../out/i18n/close/pytest-first.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/pytest.exit](../out/i18n/close/pytest.exit) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/pytest.txt](../out/i18n/close/pytest.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/recheck-ui.sh](../out/i18n/close/recheck-ui.sh) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/remaining-candidates.json](../out/i18n/close/remaining-candidates.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/render-widgets-dark.py](../out/i18n/close/render-widgets-dark.py) | 代码模块 render-widgets-dark | 随对应职责变更维护 |
| [out/i18n/close/render-widgets.py](../out/i18n/close/render-widgets.py) | 代码模块 render-widgets | 随对应职责变更维护 |
| [out/i18n/close/scan-summary.txt](../out/i18n/close/scan-summary.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/scan.json](../out/i18n/close/scan.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/scan.py](../out/i18n/close/scan.py) | Compatibility entry for the reviewed, fail-closed Python/QML audit. | 随对应职责变更维护 |
| [out/i18n/close/triage.txt](../out/i18n/close/triage.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/verify.sh](../out/i18n/close/verify.sh) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/zh-CN-dark-shots-final.txt](../out/i18n/close/zh-CN-dark-shots-final.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/zh-CN-dark/01-chat.png](../out/i18n/close/zh-CN-dark/01-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/zh-CN-dark/02-settings-list.png](../out/i18n/close/zh-CN-dark/02-settings-list.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/zh-CN-dark/03-settings-provider.png](../out/i18n/close/zh-CN-dark/03-settings-provider.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/zh-CN-dark/04-tool-card-and-todo.png](../out/i18n/close/zh-CN-dark/04-tool-card-and-todo.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/zh-CN-dark/05-todo-expanded.png](../out/i18n/close/zh-CN-dark/05-todo-expanded.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/zh-CN-shots-final.txt](../out/i18n/close/zh-CN-shots-final.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/zh-CN/01-chat.png](../out/i18n/close/zh-CN/01-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/zh-CN/02-settings-list.png](../out/i18n/close/zh-CN/02-settings-list.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/zh-CN/03-settings-provider.png](../out/i18n/close/zh-CN/03-settings-provider.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/zh-CN/04-tool-card-and-todo.png](../out/i18n/close/zh-CN/04-tool-card-and-todo.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/zh-CN/05-todo-expanded.png](../out/i18n/close/zh-CN/05-todo-expanded.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/zh-dark-shots.txt](../out/i18n/close/zh-dark-shots.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/zh-dark/01-chat.png](../out/i18n/close/zh-dark/01-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/zh-dark/02-settings-list.png](../out/i18n/close/zh-dark/02-settings-list.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/zh-dark/03-settings-provider.png](../out/i18n/close/zh-dark/03-settings-provider.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/zh-dark/04-tool-card-and-todo.png](../out/i18n/close/zh-dark/04-tool-card-and-todo.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/zh-dark/05-todo-expanded.png](../out/i18n/close/zh-dark/05-todo-expanded.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/zh-shots.exit](../out/i18n/close/zh-shots.exit) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/close/zh-shots.txt](../out/i18n/close/zh-shots.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/contact-sheet.png](../out/i18n/contact-sheet.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/coverage-summary.txt](../out/i18n/coverage-summary.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/coverage.json](../out/i18n/coverage.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/deva-coverage.txt](../out/i18n/deva-coverage.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/en-dark-chat.png](../out/i18n/en-dark-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/en-dark-settings-general.png](../out/i18n/en-dark-settings-general.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/en-light-chat.png](../out/i18n/en-light-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/en-light-settings-general.png](../out/i18n/en-light-settings-general.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/files-retest.exit](../out/i18n/files-retest.exit) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/files-retest.txt](../out/i18n/files-retest.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final-inspection.txt](../out/i18n/final-inspection.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/RECOVERY.md](../out/i18n/final/RECOVERY.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/audit.py](../out/i18n/final/audit.py) | Recheck the frozen review and current Python/QML inventory; unknowns fail closed. | 随对应职责变更维护 |
| [out/i18n/final/baseline-scan.json](../out/i18n/final/baseline-scan.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/cards-test.txt](../out/i18n/final/cards-test.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/catalog-final-tests.exit](../out/i18n/final/catalog-final-tests.exit) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/catalog-final-tests.txt](../out/i18n/final/catalog-final-tests.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/cli-en-0.txt](../out/i18n/final/cli-en-0.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/cli-en-1.txt](../out/i18n/final/cli-en-1.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/cli-en-2.txt](../out/i18n/final/cli-en-2.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/cli-en-3.txt](../out/i18n/final/cli-en-3.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/cli-en-4.txt](../out/i18n/final/cli-en-4.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/cli-en-5.txt](../out/i18n/final/cli-en-5.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/cli-en-6.txt](../out/i18n/final/cli-en-6.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/cli-evidence.py](../out/i18n/final/cli-evidence.py) | Safe actual CLI invocations, captured separately from this evidence runner. | 随对应职责变更维护 |
| [out/i18n/final/cli-evidence.txt](../out/i18n/final/cli-evidence.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/cli-mapping.json](../out/i18n/final/cli-mapping.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/cli-results.json](../out/i18n/final/cli-results.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/cli-tests.exit](../out/i18n/final/cli-tests.exit) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/cli-tests.txt](../out/i18n/final/cli-tests.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/cli-zh-CN-0.txt](../out/i18n/final/cli-zh-CN-0.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/cli-zh-CN-1.txt](../out/i18n/final/cli-zh-CN-1.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/cli-zh-CN-2.txt](../out/i18n/final/cli-zh-CN-2.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/cli-zh-CN-3.txt](../out/i18n/final/cli-zh-CN-3.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/cli-zh-CN-4.txt](../out/i18n/final/cli-zh-CN-4.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/cli-zh-CN-5.txt](../out/i18n/final/cli-zh-CN-5.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/cli-zh-CN-6.txt](../out/i18n/final/cli-zh-CN-6.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/commands.sh](../out/i18n/final/commands.sh) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/contrast.json](../out/i18n/final/contrast.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/current-scan.csv](../out/i18n/final/current-scan.csv) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/current-scan.json](../out/i18n/final/current-scan.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/display-mapping.json](../out/i18n/final/display-mapping.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/display-sweep.json](../out/i18n/final/display-sweep.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/display-sweep.py](../out/i18n/final/display-sweep.py) | Exercise every display template without translating protocol payloads. | 随对应职责变更维护 |
| [out/i18n/final/en-dark-body.png](../out/i18n/final/en-dark-body.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/en-dark-chat.png](../out/i18n/final/en-dark-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/en-dark-settings-general.png](../out/i18n/final/en-dark-settings-general.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/en-dark-widgets.txt](../out/i18n/final/en-dark-widgets.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/en-dark/01-chat.png](../out/i18n/final/en-dark/01-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/en-dark/02-settings-list.png](../out/i18n/final/en-dark/02-settings-list.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/en-dark/03-settings-provider.png](../out/i18n/final/en-dark/03-settings-provider.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/en-dark/04-tool-card-and-todo.png](../out/i18n/final/en-dark/04-tool-card-and-todo.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/en-dark/05-todo-expanded.png](../out/i18n/final/en-dark/05-todo-expanded.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/en-light-body.png](../out/i18n/final/en-light-body.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/en-light-chat.png](../out/i18n/final/en-light-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/en-light-settings-general.png](../out/i18n/final/en-light-settings-general.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/en-widgets.txt](../out/i18n/final/en-widgets.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/en/01-chat.png](../out/i18n/final/en/01-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/en/02-settings-list.png](../out/i18n/final/en/02-settings-list.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/en/03-settings-provider.png](../out/i18n/final/en/03-settings-provider.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/en/04-tool-card-and-todo.png](../out/i18n/final/en/04-tool-card-and-todo.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/en/05-todo-expanded.png](../out/i18n/final/en/05-todo-expanded.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/extra-review.json](../out/i18n/final/extra-review.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/fix-tests.exit](../out/i18n/final/fix-tests.exit) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/fix-tests.txt](../out/i18n/final/fix-tests.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/live-settings-first.txt](../out/i18n/final/live-settings-first.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/live-settings.exit](../out/i18n/final/live-settings.exit) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/live-settings.py](../out/i18n/final/live-settings.py) | Verify the settings object survives language changes on the same open panel. | 随对应职责变更维护 |
| [out/i18n/final/live-settings.txt](../out/i18n/final/live-settings.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/prepush.txt](../out/i18n/final/prepush.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/pytest-final.exit](../out/i18n/final/pytest-final.exit) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/pytest-final.txt](../out/i18n/final/pytest-final.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/pytest-first.exit](../out/i18n/final/pytest-first.exit) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/pytest-first.txt](../out/i18n/final/pytest-first.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/pytest-interim.exit](../out/i18n/final/pytest-interim.exit) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/pytest-interim.txt](../out/i18n/final/pytest-interim.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/qml-review.json](../out/i18n/final/qml-review.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/qml-shots.exit](../out/i18n/final/qml-shots.exit) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/qml-shots.txt](../out/i18n/final/qml-shots.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/render.py](../out/i18n/final/render.py) | 代码模块 render | 随对应职责变更维护 |
| [out/i18n/final/render.txt](../out/i18n/final/render.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/review-742.csv](../out/i18n/final/review-742.csv) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/review-742.json](../out/i18n/final/review-742.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/scan-summary.txt](../out/i18n/final/scan-summary.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/screenshots.md](../out/i18n/final/screenshots.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/screenshots.sha256](../out/i18n/final/screenshots.sha256) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/source-changes.txt](../out/i18n/final/source-changes.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/summary.json](../out/i18n/final/summary.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/tables-mapping.json](../out/i18n/final/tables-mapping.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/theme-unchanged.txt](../out/i18n/final/theme-unchanged.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/translation-calls.json](../out/i18n/final/translation-calls.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/translation-corrections.json](../out/i18n/final/translation-corrections.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/ui-focused.exit](../out/i18n/final/ui-focused.exit) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/ui-focused.txt](../out/i18n/final/ui-focused.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/ui-mapping.json](../out/i18n/final/ui-mapping.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/zh-CN-dark-body.png](../out/i18n/final/zh-CN-dark-body.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/zh-CN-dark-chat.png](../out/i18n/final/zh-CN-dark-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/zh-CN-dark-settings-general.png](../out/i18n/final/zh-CN-dark-settings-general.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/zh-CN-dark-widgets.txt](../out/i18n/final/zh-CN-dark-widgets.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/zh-CN-dark/01-chat.png](../out/i18n/final/zh-CN-dark/01-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/zh-CN-dark/02-settings-list.png](../out/i18n/final/zh-CN-dark/02-settings-list.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/zh-CN-dark/03-settings-provider.png](../out/i18n/final/zh-CN-dark/03-settings-provider.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/zh-CN-dark/04-tool-card-and-todo.png](../out/i18n/final/zh-CN-dark/04-tool-card-and-todo.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/zh-CN-dark/05-todo-expanded.png](../out/i18n/final/zh-CN-dark/05-todo-expanded.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/zh-CN-light-body.png](../out/i18n/final/zh-CN-light-body.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/zh-CN-light-chat.png](../out/i18n/final/zh-CN-light-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/zh-CN-light-settings-general.png](../out/i18n/final/zh-CN-light-settings-general.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/zh-CN-widgets.txt](../out/i18n/final/zh-CN-widgets.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/zh-CN/01-chat.png](../out/i18n/final/zh-CN/01-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/zh-CN/02-settings-list.png](../out/i18n/final/zh-CN/02-settings-list.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/zh-CN/03-settings-provider.png](../out/i18n/final/zh-CN/03-settings-provider.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/zh-CN/04-tool-card-and-todo.png](../out/i18n/final/zh-CN/04-tool-card-and-todo.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/final/zh-CN/05-todo-expanded.png](../out/i18n/final/zh-CN/05-todo-expanded.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/focused.exit](../out/i18n/focused.exit) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/focused.txt](../out/i18n/focused.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/initial-git.txt](../out/i18n/initial-git.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/initial-test.txt](../out/i18n/initial-test.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/live-settings.exit](../out/i18n/live-settings.exit) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/live-settings.txt](../out/i18n/live-settings.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/live_settings_check.py](../out/i18n/live_settings_check.py) | Verify the settings object survives language changes on the same open panel. | 随对应职责变更维护 |
| [out/i18n/mount-retest.exit](../out/i18n/mount-retest.exit) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/mount-retest.txt](../out/i18n/mount-retest.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/native-test.exit](../out/i18n/native-test.exit) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/native-test.txt](../out/i18n/native-test.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/pytest-first.txt](../out/i18n/pytest-first.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/pytest-interrupted.exit](../out/i18n/pytest-interrupted.exit) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/pytest-interrupted.txt](../out/i18n/pytest-interrupted.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/pytest.exit](../out/i18n/pytest.exit) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/pytest.txt](../out/i18n/pytest.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/python-literal-candidates.json](../out/i18n/python-literal-candidates.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/qml-inventory.json](../out/i18n/qml-inventory.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/remaining-review.md](../out/i18n/remaining-review.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/resources-test.exit](../out/i18n/resources-test.exit) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/resources-test.txt](../out/i18n/resources-test.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/screenshots.sh](../out/i18n/screenshots.sh) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/screenshots.sha256](../out/i18n/screenshots.sha256) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/verify.sh](../out/i18n/verify.sh) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/zh-CN-dark-chat.png](../out/i18n/zh-CN-dark-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/zh-CN-dark-settings-general.png](../out/i18n/zh-CN-dark-settings-general.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/zh-CN-light-chat.png](../out/i18n/zh-CN-light-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/i18n/zh-CN-light-settings-general.png](../out/i18n/zh-CN-light-settings-general.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/REPORT.md](../out/latest-parity/REPORT.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/ab-font/ghead-8.625pt-y5.png](../out/latest-parity/ab-font/ghead-8.625pt-y5.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/ab-font/ghead-8.75pt-y5.png](../out/latest-parity/ab-font/ghead-8.75pt-y5.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/criteria1-rerun.log](../out/latest-parity/criteria1-rerun.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/criteria2-3-rerun.log](../out/latest-parity/criteria2-3-rerun.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/criteria4-rerun.log](../out/latest-parity/criteria4-rerun.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/delta-histogram.log](../out/latest-parity/delta-histogram.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/deva-18pages.log](../out/latest-parity/deva-18pages.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/deva/chat-deva.png](../out/latest-parity/deva/chat-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/deva/ctx-menu-deva.png](../out/latest-parity/deva/ctx-menu-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/deva/dark-chat-deva.png](../out/latest-parity/deva/dark-chat-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/deva/delete-confirm-deva.png](../out/latest-parity/deva/delete-confirm-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/deva/empty-deva.png](../out/latest-parity/deva/empty-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/deva/first-run-deva.png](../out/latest-parity/deva/first-run-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/deva/focus-composer-deva.png](../out/latest-parity/deva/focus-composer-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/deva/hover-thread-deva.png](../out/latest-parity/deva/hover-thread-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/deva/long-bottom-deva.png](../out/latest-parity/deva/long-bottom-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/deva/long-mid-deva.png](../out/latest-parity/deva/long-mid-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/deva/model-picker-deva.png](../out/latest-parity/deva/model-picker-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/deva/search-none-deva.png](../out/latest-parity/deva/search-none-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/deva/search-open-deva.png](../out/latest-parity/deva/search-open-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/deva/search-results-deva.png](../out/latest-parity/deva/search-results-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/deva/settings-about-deva.png](../out/latest-parity/deva/settings-about-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/deva/settings-extensions-deva.png](../out/latest-parity/deva/settings-extensions-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/deva/settings-general-deva.png](../out/latest-parity/deva/settings-general-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/deva/settings-models-deva.png](../out/latest-parity/deva/settings-models-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/final-probe.log](../out/latest-parity/final-probe.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gap-probe.log](../out/latest-parity/gap-probe.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gap-probe2.log](../out/latest-parity/gap-probe2.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gap-probe3.log](../out/latest-parity/gap-probe3.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gap-probe4.log](../out/latest-parity/gap-probe4.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/body-deva.png](../out/latest-parity/gaps/body-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/body-qml.png](../out/latest-parity/gaps/body-qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/ctx-menu-deva.png](../out/latest-parity/gaps/ctx-menu-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/ctx-menu-qml.png](../out/latest-parity/gaps/ctx-menu-qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/delete-confirm-deva.png](../out/latest-parity/gaps/delete-confirm-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/delete-confirm-qml.png](../out/latest-parity/gaps/delete-confirm-qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/footer-deva.png](../out/latest-parity/gaps/footer-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/footer-qml.png](../out/latest-parity/gaps/footer-qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/footer2-deva.png](../out/latest-parity/gaps/footer2-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/footer2-qml.png](../out/latest-parity/gaps/footer2-qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/footicon-deva.png](../out/latest-parity/gaps/footicon-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/footicon-qml.png](../out/latest-parity/gaps/footicon-qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/hover-deva.png](../out/latest-parity/gaps/hover-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/hover-qml.png](../out/latest-parity/gaps/hover-qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/menus-deva.png](../out/latest-parity/gaps/menus-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/menus-qml.png](../out/latest-parity/gaps/menus-qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/model-picker-deva.png](../out/latest-parity/gaps/model-picker-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/model-picker-qml.png](../out/latest-parity/gaps/model-picker-qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/picker-deva.png](../out/latest-parity/gaps/picker-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/picker-qml.png](../out/latest-parity/gaps/picker-qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/set-full-deva.png](../out/latest-parity/gaps/set-full-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/set-full-qml.png](../out/latest-parity/gaps/set-full-qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/set-top-deva.png](../out/latest-parity/gaps/set-top-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/set-top-qml.png](../out/latest-parity/gaps/set-top-qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/settings-general-deva.png](../out/latest-parity/gaps/settings-general-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/settings-general-qml.png](../out/latest-parity/gaps/settings-general-qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/side-bottom-deva.png](../out/latest-parity/gaps/side-bottom-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/side-bottom-qml.png](../out/latest-parity/gaps/side-bottom-qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/sidefoot-deva.png](../out/latest-parity/gaps/sidefoot-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/sidefoot-qml.png](../out/latest-parity/gaps/sidefoot-qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/winctl-deva.png](../out/latest-parity/gaps/winctl-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/winctl-qml.png](../out/latest-parity/gaps/winctl-qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/z-dark-chat-deva-1080-0.png](../out/latest-parity/gaps/z-dark-chat-deva-1080-0.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/z-dark-chat-deva-380-180.png](../out/latest-parity/gaps/z-dark-chat-deva-380-180.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/z-dark-chat-qml-1080-0.png](../out/latest-parity/gaps/z-dark-chat-qml-1080-0.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/z-dark-chat-qml-380-180.png](../out/latest-parity/gaps/z-dark-chat-qml-380-180.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/z-empty-deva-0-60.png](../out/latest-parity/gaps/z-empty-deva-0-60.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/z-empty-deva-380-300.png](../out/latest-parity/gaps/z-empty-deva-380-300.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/z-empty-qml-0-60.png](../out/latest-parity/gaps/z-empty-qml-0-60.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/z-empty-qml-380-300.png](../out/latest-parity/gaps/z-empty-qml-380-300.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/z-long-mid-deva-300-40.png](../out/latest-parity/gaps/z-long-mid-deva-300-40.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/z-long-mid-qml-300-40.png](../out/latest-parity/gaps/z-long-mid-qml-300-40.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/z-settings-general-deva-0-60.png](../out/latest-parity/gaps/z-settings-general-deva-0-60.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/z-settings-general-deva-1080-0.png](../out/latest-parity/gaps/z-settings-general-deva-1080-0.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/z-settings-general-qml-0-60.png](../out/latest-parity/gaps/z-settings-general-qml-0-60.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/gaps/z-settings-general-qml-1080-0.png](../out/latest-parity/gaps/z-settings-general-qml-1080-0.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/a-rename-select-archive-probe.log](../out/latest-parity/logs/a-rename-select-archive-probe.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c5-ctx-confirm.log](../out/latest-parity/logs/c5-ctx-confirm.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c5-ctx-menu-shoot.err](../out/latest-parity/logs/c5-ctx-menu-shoot.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c5-ctx-menu-shoot.out](../out/latest-parity/logs/c5-ctx-menu-shoot.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c5-delete-confirm-shoot.err](../out/latest-parity/logs/c5-delete-confirm-shoot.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c5-delete-confirm-shoot.out](../out/latest-parity/logs/c5-delete-confirm-shoot.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c5-page-diff18.log](../out/latest-parity/logs/c5-page-diff18.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c6-d1-chipfill-final.log](../out/latest-parity/logs/c6-d1-chipfill-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c6-d1-ghead-font.log](../out/latest-parity/logs/c6-d1-ghead-font.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c6-d1-region-attr-final.log](../out/latest-parity/logs/c6-d1-region-attr-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c6-d1-subgeom-final.log](../out/latest-parity/logs/c6-d1-subgeom-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c6-d1-verify-final.log](../out/latest-parity/logs/c6-d1-verify-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c6-d2-final.log](../out/latest-parity/logs/c6-d2-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c6-d3-attribution-final.log](../out/latest-parity/logs/c6-d3-attribution-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c6-d3-banddiff-before.log](../out/latest-parity/logs/c6-d3-banddiff-before.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c6-d3-banddiff-final.log](../out/latest-parity/logs/c6-d3-banddiff-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c6-d3-chipband-x-final.log](../out/latest-parity/logs/c6-d3-chipband-x-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c6-d3-d2-final.log](../out/latest-parity/logs/c6-d3-d2-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c6-delta-histogram-final.log](../out/latest-parity/logs/c6-delta-histogram-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c6-delta-histogram.log](../out/latest-parity/logs/c6-delta-histogram.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c6-e6-darkchat-card.log](../out/latest-parity/logs/c6-e6-darkchat-card.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c6-model-picker-probe.err](../out/latest-parity/logs/c6-model-picker-probe.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c6-model-picker-probe.log](../out/latest-parity/logs/c6-model-picker-probe.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c6-mp-reshoot-final.err](../out/latest-parity/logs/c6-mp-reshoot-final.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c6-mp-reshoot-final.out](../out/latest-parity/logs/c6-mp-reshoot-final.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c6-mp-shoot.err](../out/latest-parity/logs/c6-mp-shoot.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c6-mp-shoot.out](../out/latest-parity/logs/c6-mp-shoot.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c6-page-diff18-before.log](../out/latest-parity/logs/c6-page-diff18-before.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c6-page-diff18-final.log](../out/latest-parity/logs/c6-page-diff18-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c6-page-diff18.log](../out/latest-parity/logs/c6-page-diff18.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c7-mp-shoot.err](../out/latest-parity/logs/c7-mp-shoot.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c7-mp-shoot.out](../out/latest-parity/logs/c7-mp-shoot.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/c7-page-diff18-final.log](../out/latest-parity/logs/c7-page-diff18-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/chat-image-block.log](../out/latest-parity/logs/chat-image-block.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/chat-table-geometry.log](../out/latest-parity/logs/chat-table-geometry.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/criterion1-pairwise.log](../out/latest-parity/logs/criterion1-pairwise.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/criterion2-search-rows.log](../out/latest-parity/logs/criterion2-search-rows.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/criterion3-focus-border.log](../out/latest-parity/logs/criterion3-focus-border.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/criterion4-delete-current.log](../out/latest-parity/logs/criterion4-delete-current.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/criterion4-delete-items.log](../out/latest-parity/logs/criterion4-delete-items.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/criterion4-delete-tree.log](../out/latest-parity/logs/criterion4-delete-tree.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/criterion4-delete.log](../out/latest-parity/logs/criterion4-delete.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/criterion4-menu-box.log](../out/latest-parity/logs/criterion4-menu-box.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/criterion4-menu-rows.log](../out/latest-parity/logs/criterion4-menu-rows.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/d-a-tests-context-shell.log](../out/latest-parity/logs/d-a-tests-context-shell.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/d-b-tests-model-picker.log](../out/latest-parity/logs/d-b-tests-model-picker.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/d-c-tests-context-settings.log](../out/latest-parity/logs/d-c-tests-context-settings.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/d-c6-subgeom-final.log](../out/latest-parity/logs/d-c6-subgeom-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/d-criterion1.log](../out/latest-parity/logs/d-criterion1.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/d-criterion2-3.log](../out/latest-parity/logs/d-criterion2-3.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/d-criterion4.log](../out/latest-parity/logs/d-criterion4.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/d-delta-histogram.log](../out/latest-parity/logs/d-delta-histogram.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/d-page-diff18-final.log](../out/latest-parity/logs/d-page-diff18-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/d-pytest-full-rerun.log](../out/latest-parity/logs/d-pytest-full-rerun.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/d-pytest-full.log](../out/latest-parity/logs/d-pytest-full.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/d-pytest-sidebar-single.log](../out/latest-parity/logs/d-pytest-sidebar-single.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/d-settings-backdrop-content.log](../out/latest-parity/logs/d-settings-backdrop-content.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/d1-mask-attribution.log](../out/latest-parity/logs/d1-mask-attribution.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/d1-shadow-staleness.log](../out/latest-parity/logs/d1-shadow-staleness.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/d2-four-edges-sampling.log](../out/latest-parity/logs/d2-four-edges-sampling.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/dark-composer-ab.log](../out/latest-parity/logs/dark-composer-ab.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/dark-fix-page-diff18.log](../out/latest-parity/logs/dark-fix-page-diff18.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/dark-table-colors.log](../out/latest-parity/logs/dark-table-colors.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/delete-backdrop-content.log](../out/latest-parity/logs/delete-backdrop-content.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/empty-avatar-diff.log](../out/latest-parity/logs/empty-avatar-diff.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/empty-cards.log](../out/latest-parity/logs/empty-cards.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/item2-body-tests.log](../out/latest-parity/logs/item2-body-tests.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/item2-chat-shot.log](../out/latest-parity/logs/item2-chat-shot.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/item2-git-show-2a6e2a3.log](../out/latest-parity/logs/item2-git-show-2a6e2a3.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/item2-git-show-dc05e31.log](../out/latest-parity/logs/item2-git-show-dc05e31.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/item2-open-items.log](../out/latest-parity/logs/item2-open-items.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/item3-pytest-full-baseline-env.log](../out/latest-parity/logs/item3-pytest-full-baseline-env.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/item3-pytest-full-envfull.log](../out/latest-parity/logs/item3-pytest-full-envfull.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/long-active-row.log](../out/latest-parity/logs/long-active-row.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/long-body-content.log](../out/latest-parity/logs/long-body-content.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/long-list-rows.log](../out/latest-parity/logs/long-list-rows.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/page-diff18-after-rerun.txt](../out/latest-parity/logs/page-diff18-after-rerun.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/page-diff18-after.txt](../out/latest-parity/logs/page-diff18-after.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/page-diff18-before.txt](../out/latest-parity/logs/page-diff18-before.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/page-diff18-table.csv](../out/latest-parity/logs/page-diff18-table.csv) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/page-diff18-table.md](../out/latest-parity/logs/page-diff18-table.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/pytest-affected-final.log](../out/latest-parity/logs/pytest-affected-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/pytest-ctx-menu-final.log](../out/latest-parity/logs/pytest-ctx-menu-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/pytest-full-final.log](../out/latest-parity/logs/pytest-full-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/pytest-full-ignore-interactive-final.log](../out/latest-parity/logs/pytest-full-ignore-interactive-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/pytest-model-picker-final.log](../out/latest-parity/logs/pytest-model-picker-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/pytest-segv-head-full.log](../out/latest-parity/logs/pytest-segv-head-full.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/pytest-segv-head-repro.log](../out/latest-parity/logs/pytest-segv-head-repro.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/qml18-check.txt](../out/latest-parity/logs/qml18-check.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/qml18-rerun.log](../out/latest-parity/logs/qml18-rerun.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/rail-bot-icon.log](../out/latest-parity/logs/rail-bot-icon.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/raster-baseline-empty.log](../out/latest-parity/logs/raster-baseline-empty.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/repro-sidebar-pair-after.log](../out/latest-parity/logs/repro-sidebar-pair-after.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/repro-sidebar-pair-before.log](../out/latest-parity/logs/repro-sidebar-pair-before.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/scrollbar-pixels.log](../out/latest-parity/logs/scrollbar-pixels.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/search-caret.log](../out/latest-parity/logs/search-caret.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/search-none-offset.log](../out/latest-parity/logs/search-none-offset.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/settings-backdrop-content.log](../out/latest-parity/logs/settings-backdrop-content.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/settings-backdrop-pixels.log](../out/latest-parity/logs/settings-backdrop-pixels.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/wctl-page-diff-after.log](../out/latest-parity/logs/wctl-page-diff-after.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/wctl-page-diff-before.log](../out/latest-parity/logs/wctl-page-diff-before.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/wctl-pytest.log](../out/latest-parity/logs/wctl-pytest.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/wctl-shot-chat.log](../out/latest-parity/logs/wctl-shot-chat.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/wctl-shot-settings.log](../out/latest-parity/logs/wctl-shot-settings.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/logs/window-controls.log](../out/latest-parity/logs/window-controls.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/deva-css.log](../out/latest-parity/models-closeout/deva-css.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/deva-detail.log](../out/latest-parity/models-closeout/deva-detail.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/deva-head.log](../out/latest-parity/models-closeout/deva-head.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/deva-tsx-index.log](../out/latest-parity/models-closeout/deva-tsx-index.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/deva-wrench.log](../out/latest-parity/models-closeout/deva-wrench.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/fg-token.log](../out/latest-parity/models-closeout/fg-token.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/head.log](../out/latest-parity/models-closeout/head.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/measure.log](../out/latest-parity/models-closeout/measure.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/measure.py](../out/latest-parity/models-closeout/measure.py) | Compare only Models using the repository PNG decoder; never changes inputs. | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/metrics.json](../out/latest-parity/models-closeout/metrics.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/newtests-2.log](../out/latest-parity/models-closeout/newtests-2.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/newtests-2.rc](../out/latest-parity/models-closeout/newtests-2.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/newtests-3.log](../out/latest-parity/models-closeout/newtests-3.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/newtests-3.rc](../out/latest-parity/models-closeout/newtests-3.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/newtests.log](../out/latest-parity/models-closeout/newtests.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/newtests.rc](../out/latest-parity/models-closeout/newtests.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/pane-css.log](../out/latest-parity/models-closeout/pane-css.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/probe_ids.log](../out/latest-parity/models-closeout/probe_ids.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/remote.log](../out/latest-parity/models-closeout/remote.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/settings-models-after.png](../out/latest-parity/models-closeout/settings-models-after.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/settings-models-before.png](../out/latest-parity/models-closeout/settings-models-before.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/shot-after.log](../out/latest-parity/models-closeout/shot-after.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/shot-after.rc](../out/latest-parity/models-closeout/shot-after.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/shot-before.log](../out/latest-parity/models-closeout/shot-before.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/shot-before.rc](../out/latest-parity/models-closeout/shot-before.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/source-hashes.log](../out/latest-parity/models-closeout/source-hashes.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/status.log](../out/latest-parity/models-closeout/status.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/test-models.log](../out/latest-parity/models-closeout/test-models.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/test-models.rc](../out/latest-parity/models-closeout/test-models.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/test-shell.log](../out/latest-parity/models-closeout/test-shell.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/test-shell.rc](../out/latest-parity/models-closeout/test-shell.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/tests-before.log](../out/latest-parity/models-closeout/tests-before.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/tests-before.rc](../out/latest-parity/models-closeout/tests-before.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/models-closeout/verify.log](../out/latest-parity/models-closeout/verify.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/page-diff-table.txt](../out/latest-parity/page-diff-table.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/pixlib.py](../out/latest-parity/pixlib.py) | 逐页对比用的极简像素工具（环境里没有 PIL/numpy/ImageMagick，靠标准库解 PNG）。 | 随对应职责变更维护 |
| [out/latest-parity/probe-body.log](../out/latest-parity/probe-body.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/probe-empty.log](../out/latest-parity/probe-empty.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/probe-final2.log](../out/latest-parity/probe-final2.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/probe-gaps2.log](../out/latest-parity/probe-gaps2.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/probe-hover.log](../out/latest-parity/probe-hover.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/probe-hover2.log](../out/latest-parity/probe-hover2.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/probe-mask.log](../out/latest-parity/probe-mask.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/probe-rail.log](../out/latest-parity/probe-rail.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/probe-scroll.log](../out/latest-parity/probe-scroll.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/probe-settings.log](../out/latest-parity/probe-settings.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/probes/c1_three_pages.py](../out/latest-parity/probes/c1_three_pages.py) | 代码模块 c1_three_pages | 随对应职责变更维护 |
| [out/latest-parity/probes/c2_c3_search_and_focus.py](../out/latest-parity/probes/c2_c3_search_and_focus.py) | 代码模块 c2_c3_search_and_focus | 随对应职责变更维护 |
| [out/latest-parity/probes/c4_delete_dialog.py](../out/latest-parity/probes/c4_delete_dialog.py) | 代码模块 c4_delete_dialog | 随对应职责变更维护 |
| [out/latest-parity/probes/c4_stub_scan.py](../out/latest-parity/probes/c4_stub_scan.py) | 代码模块 c4_stub_scan | 随对应职责变更维护 |
| [out/latest-parity/probes/c5_ctx_confirm.py](../out/latest-parity/probes/c5_ctx_confirm.py) | ctx-menu / delete-confirm 的可观测判据探针（真实鼠标事件，不直接调槽位）。 | 随对应职责变更维护 |
| [out/latest-parity/probes/c6_band_diff.py](../out/latest-parity/probes/c6_band_diff.py) | 代码模块 c6_band_diff | 随对应职责变更维护 |
| [out/latest-parity/probes/c6_d1_region_attr.py](../out/latest-parity/probes/c6_d1_region_attr.py) | 代码模块 c6_d1_region_attr | 随对应职责变更维护 |
| [out/latest-parity/probes/c6_d2_edges.py](../out/latest-parity/probes/c6_d2_edges.py) | 代码模块 c6_d2_edges | 随对应职责变更维护 |
| [out/latest-parity/probes/c6_d3_attribution.py](../out/latest-parity/probes/c6_d3_attribution.py) | 代码模块 c6_d3_attribution | 随对应职责变更维护 |
| [out/latest-parity/probes/c6_d3_white_bbox.py](../out/latest-parity/probes/c6_d3_white_bbox.py) | 代码模块 c6_d3_white_bbox | 随对应职责变更维护 |
| [out/latest-parity/probes/c6_delta_histogram.py](../out/latest-parity/probes/c6_delta_histogram.py) | 代码模块 c6_delta_histogram | 随对应职责变更维护 |
| [out/latest-parity/probes/c6_ghead_font.py](../out/latest-parity/probes/c6_ghead_font.py) | D1 分组标题字号：11.5px 在 Qt 侧无法表达，实测落在 11px 或 12px 两端。 | 随对应职责变更维护 |
| [out/latest-parity/probes/c6_model_picker.py](../out/latest-parity/probes/c6_model_picker.py) | D1/D2/G5 真实鼠标探针：点输入区模型贴片 / 思考等级贴片，量弹层内容与四边描边。 | 随对应职责变更维护 |
| [out/latest-parity/probes/c6_panel_subgeom.py](../out/latest-parity/probes/c6_panel_subgeom.py) | D1 子几何：面板外框 / 分组标题 / 模型行 / 勾选位的相对墨迹范围。 | 随对应职责变更维护 |
| [out/latest-parity/probes/dark_composer_ab.py](../out/latest-parity/probes/dark_composer_ab.py) | dark-chat 输入卡片修复的前后对照：只读 PNG，不改仓库。 | 随对应职责变更维护 |
| [out/latest-parity/probes/dark_rootcause.py](../out/latest-parity/probes/dark_rootcause.py) | 代码模块 dark_rootcause | 随对应职责变更维护 |
| [out/latest-parity/probes/mask_attribution.py](../out/latest-parity/probes/mask_attribution.py) | A5/F3 遮罩归因：拆分弹窗外/弹窗内差异，核对 QML vs deva 取样 RGB。 | 随对应职责变更维护 |
| [out/latest-parity/probes/open_items_probe.py](../out/latest-parity/probes/open_items_probe.py) | Read-only measurements for the still-open parity items. | 随对应职责变更维护 |
| [out/latest-parity/pytest-full-final.log](../out/latest-parity/pytest-full-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml-18pages.log](../out/latest-parity/qml-18pages.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml-run-2102.log](../out/latest-parity/qml-run-2102.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/chat.err](../out/latest-parity/qml/chat.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/chat.out](../out/latest-parity/qml/chat.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/chat.png](../out/latest-parity/qml/chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/ctx-menu.err](../out/latest-parity/qml/ctx-menu.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/ctx-menu.out](../out/latest-parity/qml/ctx-menu.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/ctx-menu.png](../out/latest-parity/qml/ctx-menu.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/dark-chat.err](../out/latest-parity/qml/dark-chat.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/dark-chat.out](../out/latest-parity/qml/dark-chat.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/dark-chat.png](../out/latest-parity/qml/dark-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/delete-confirm.err](../out/latest-parity/qml/delete-confirm.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/delete-confirm.out](../out/latest-parity/qml/delete-confirm.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/delete-confirm.png](../out/latest-parity/qml/delete-confirm.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/empty.err](../out/latest-parity/qml/empty.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/empty.out](../out/latest-parity/qml/empty.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/empty.png](../out/latest-parity/qml/empty.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/first-run.err](../out/latest-parity/qml/first-run.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/first-run.out](../out/latest-parity/qml/first-run.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/first-run.png](../out/latest-parity/qml/first-run.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/focus-composer.err](../out/latest-parity/qml/focus-composer.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/focus-composer.out](../out/latest-parity/qml/focus-composer.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/focus-composer.png](../out/latest-parity/qml/focus-composer.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/hover-thread.err](../out/latest-parity/qml/hover-thread.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/hover-thread.out](../out/latest-parity/qml/hover-thread.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/hover-thread.png](../out/latest-parity/qml/hover-thread.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/long-bottom.err](../out/latest-parity/qml/long-bottom.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/long-bottom.out](../out/latest-parity/qml/long-bottom.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/long-bottom.png](../out/latest-parity/qml/long-bottom.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/long-mid.err](../out/latest-parity/qml/long-mid.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/long-mid.out](../out/latest-parity/qml/long-mid.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/long-mid.png](../out/latest-parity/qml/long-mid.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/model-picker.err](../out/latest-parity/qml/model-picker.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/model-picker.out](../out/latest-parity/qml/model-picker.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/model-picker.png](../out/latest-parity/qml/model-picker.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/search-none.err](../out/latest-parity/qml/search-none.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/search-none.out](../out/latest-parity/qml/search-none.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/search-none.png](../out/latest-parity/qml/search-none.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/search-open.err](../out/latest-parity/qml/search-open.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/search-open.out](../out/latest-parity/qml/search-open.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/search-open.png](../out/latest-parity/qml/search-open.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/search-results.err](../out/latest-parity/qml/search-results.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/search-results.out](../out/latest-parity/qml/search-results.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/search-results.png](../out/latest-parity/qml/search-results.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/settings-about.err](../out/latest-parity/qml/settings-about.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/settings-about.out](../out/latest-parity/qml/settings-about.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/settings-about.png](../out/latest-parity/qml/settings-about.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/settings-extensions.err](../out/latest-parity/qml/settings-extensions.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/settings-extensions.out](../out/latest-parity/qml/settings-extensions.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/settings-extensions.png](../out/latest-parity/qml/settings-extensions.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/settings-general.err](../out/latest-parity/qml/settings-general.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/settings-general.out](../out/latest-parity/qml/settings-general.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/settings-general.png](../out/latest-parity/qml/settings-general.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/settings-models-advanced.png](../out/latest-parity/qml/settings-models-advanced.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/settings-models-provider.png](../out/latest-parity/qml/settings-models-provider.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/settings-models.err](../out/latest-parity/qml/settings-models.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/settings-models.out](../out/latest-parity/qml/settings-models.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/qml/settings-models.png](../out/latest-parity/qml/settings-models.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/smoke-chat-deva.png](../out/latest-parity/smoke-chat-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/latest-parity/smoke-setmodels-deva.png](../out/latest-parity/smoke-setmodels-deva.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/after-chat.log](../out/layout-closeout/after-chat.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/after-diff.log](../out/layout-closeout/after-diff.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/after-layout.err](../out/layout-closeout/after-layout.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/after-layout.json](../out/layout-closeout/after-layout.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/after-search.log](../out/layout-closeout/after-search.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/after/chat.png](../out/layout-closeout/after/chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/after/search-none.png](../out/layout-closeout/after/search-none.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/before-chat.log](../out/layout-closeout/before-chat.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/before-diff.log](../out/layout-closeout/before-diff.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/before-layout.err](../out/layout-closeout/before-layout.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/before-layout.json](../out/layout-closeout/before-layout.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/before-search.log](../out/layout-closeout/before-search.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/before/chat.png](../out/layout-closeout/before/chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/before/search-none.png](../out/layout-closeout/before/search-none.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/deva-body.css](../out/layout-closeout/deva-body.css) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/deva-layout-summary.log](../out/layout-closeout/deva-layout-summary.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/deva-layout.json](../out/layout-closeout/deva-layout.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/deva-layout.log](../out/layout-closeout/deva-layout.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/deva-layout.rc](../out/layout-closeout/deva-layout.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/deva_layout.mjs](../out/layout-closeout/deva_layout.mjs) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/final-bands.log](../out/layout-closeout/final-bands.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/final-source-hashes.json](../out/layout-closeout/final-source-hashes.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/full-final.log](../out/layout-closeout/full-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/full-final.rc](../out/layout-closeout/full-final.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/full-step1.log](../out/layout-closeout/full-step1.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/full-step1.rc](../out/layout-closeout/full-step1.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/geometry-summary.log](../out/layout-closeout/geometry-summary.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/image-manifest.log](../out/layout-closeout/image-manifest.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/measure_geometry.py](../out/layout-closeout/measure_geometry.py) | 代码模块 measure_geometry | 随对应职责变更维护 |
| [out/layout-closeout/measure_layout.py](../out/layout-closeout/measure_layout.py) | 代码模块 measure_layout | 随对应职责变更维护 |
| [out/layout-closeout/push1.log](../out/layout-closeout/push1.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/push1.rc](../out/layout-closeout/push1.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/push2.log](../out/layout-closeout/push2.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/push2.rc](../out/layout-closeout/push2.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/remote1.log](../out/layout-closeout/remote1.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/remote2.log](../out/layout-closeout/remote2.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/scan-clean.log](../out/layout-closeout/scan-clean.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/scan-clean.rc](../out/layout-closeout/scan-clean.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/scan-mutant.log](../out/layout-closeout/scan-mutant.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/scan-mutant.rc](../out/layout-closeout/scan-mutant.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/start-head.log](../out/layout-closeout/start-head.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/start-log.log](../out/layout-closeout/start-log.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/start-remote.log](../out/layout-closeout/start-remote.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/start-status.log](../out/layout-closeout/start-status.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/target-tests.log](../out/layout-closeout/target-tests.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/layout-closeout/target-tests.rc](../out/layout-closeout/target-tests.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/body-1x.log](../out/merged-review/body-1x.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/body-1x.rc](../out/merged-review/body-1x.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/body-1x/local-image.png](../out/merged-review/body-1x/local-image.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/body-1x/results.json](../out/merged-review/body-1x/results.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/body-2x.log](../out/merged-review/body-2x.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/body-2x.rc](../out/merged-review/body-2x.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/body-2x/local-image.png](../out/merged-review/body-2x/local-image.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/body-2x/results.json](../out/merged-review/body-2x/results.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/body-tests.log](../out/merged-review/body-tests.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/body-tests.rc](../out/merged-review/body-tests.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/body_probe.py](../out/merged-review/body_probe.py) | Real QML shell body operations. A failed check is reported, never converted to PASS. | 随对应职责变更维护 |
| [out/merged-review/chat-list-after.png](../out/merged-review/chat-list-after.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/chat-list-metrics.json](../out/merged-review/chat-list-metrics.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/chat-list-shot.log](../out/merged-review/chat-list-shot.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/chat-list-shot.rc](../out/merged-review/chat-list-shot.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/ci-failed-steps.log](../out/merged-review/ci-failed-steps.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/ci-jobs.log](../out/merged-review/ci-jobs.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/ci-log-fetch.log](../out/merged-review/ci-log-fetch.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/ci-query.log](../out/merged-review/ci-query.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/code-source.log](../out/merged-review/code-source.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/commits.json](../out/merged-review/commits.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/controls-source.log](../out/merged-review/controls-source.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/controls-tests.log](../out/merged-review/controls-tests.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/controls-tests.rc](../out/merged-review/controls-tests.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/existing-fixes-tests.log](../out/merged-review/existing-fixes-tests.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/existing-fixes-tests.rc](../out/merged-review/existing-fixes-tests.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/final-verification.log](../out/merged-review/final-verification.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/input-source.log](../out/merged-review/input-source.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/list-experiment.patch](../out/merged-review/list-experiment.patch) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/list-source.log](../out/merged-review/list-source.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/list-test-before.log](../out/merged-review/list-test-before.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/list-test-before.rc](../out/merged-review/list-test-before.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/list-tests-after.log](../out/merged-review/list-tests-after.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/list-tests-after.rc](../out/merged-review/list-tests-after.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/menu-tests.log](../out/merged-review/menu-tests.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/menu-tests.rc](../out/merged-review/menu-tests.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/model-picker.png](../out/merged-review/model-picker.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/picker-image-summary.log](../out/merged-review/picker-image-summary.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/picker-metrics.json](../out/merged-review/picker-metrics.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/picker-probe.log](../out/merged-review/picker-probe.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/picker-probe.rc](../out/merged-review/picker-probe.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/picker-shot.log](../out/merged-review/picker-shot.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/picker-shot.rc](../out/merged-review/picker-shot.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/picker-source.log](../out/merged-review/picker-source.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/picker-tests.log](../out/merged-review/picker-tests.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/picker-tests.rc](../out/merged-review/picker-tests.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/picker_probe.py](../out/merged-review/picker_probe.py) | 代码模块 picker_probe | 随对应职责变更维护 |
| [out/merged-review/receipts/body-push.log](../out/merged-review/receipts/body-push.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/receipts/body-push.rc](../out/merged-review/receipts/body-push.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/receipts/body-remote.log](../out/merged-review/receipts/body-remote.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/receipts/controls-push.log](../out/merged-review/receipts/controls-push.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/receipts/controls-push.rc](../out/merged-review/receipts/controls-push.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/receipts/controls-remote.log](../out/merged-review/receipts/controls-remote.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/receipts/menu-push.log](../out/merged-review/receipts/menu-push.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/receipts/menu-push.rc](../out/merged-review/receipts/menu-push.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/receipts/menu-remote.log](../out/merged-review/receipts/menu-remote.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/receipts/perf-push.log](../out/merged-review/receipts/perf-push.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/receipts/perf-push.rc](../out/merged-review/receipts/perf-push.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/receipts/perf-remote.log](../out/merged-review/receipts/perf-remote.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/receipts/picker-push.log](../out/merged-review/receipts/picker-push.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/receipts/picker-push.rc](../out/merged-review/receipts/picker-push.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/merged-review/receipts/picker-remote.log](../out/merged-review/receipts/picker-remote.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/packaging/build-qml-default.log](../out/packaging/build-qml-default.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/packaging/build8.log](../out/packaging/build8.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/packaging/bundle-check8.log](../out/packaging/bundle-check8.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/packaging/launch8.log](../out/packaging/launch8.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/packaging/pytest-full-patchelf.log](../out/packaging/pytest-full-patchelf.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/packaging/pytest-full.log](../out/packaging/pytest-full.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/parity/deva/01-first-run.png](../out/parity/deva/01-first-run.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/parity/deva/02-settings-general.png](../out/parity/deva/02-settings-general.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/parity/deva/03-settings-models.png](../out/parity/deva/03-settings-models.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/parity/deva/04-settings-extensions.png](../out/parity/deva/04-settings-extensions.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/parity/deva/05-settings-about.png](../out/parity/deva/05-settings-about.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/parity/deva/06-after-settings.png](../out/parity/deva/06-after-settings.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/parity/deva/07-chat.png](../out/parity/deva/07-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/parity/py/01-first-run.png](../out/parity/py/01-first-run.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/parity/py/02-settings-general.png](../out/parity/py/02-settings-general.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/parity/py/03-settings-models.png](../out/parity/py/03-settings-models.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/parity/py/04-settings-extensions.png](../out/parity/py/04-settings-extensions.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/parity/py/05-settings-about.png](../out/parity/py/05-settings-about.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/parity/py/06-after-settings.png](../out/parity/py/06-after-settings.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/parity/py/07-chat.png](../out/parity/py/07-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-body/SEGFAULT-EVIDENCE.md](../out/qml-body/SEGFAULT-EVIDENCE.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-body/bordered_frame_segfault.py](../out/qml-body/bordered_frame_segfault.py) | 复现：QML 的 ``TextEdit`` 渲染 ``setBorder(1.0)`` 的 ``QTextFrame`` 段错误。 | 随对应职责变更维护 |
| [out/qml-body/frame-border0.png](../out/qml-body/frame-border0.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-body/frame-cell.png](../out/qml-body/frame-cell.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-body/segfault-border.log](../out/qml-body/segfault-border.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-body/segfault-border0.log](../out/qml-body/segfault-border0.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-body/segfault-cell.log](../out/qml-body/segfault-cell.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-body/segfault-summary.txt](../out/qml-body/segfault-summary.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-prune/MUTATION-EVIDENCE.md](../out/qml-prune/MUTATION-EVIDENCE.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/.gitignore](../out/qml-shell/.gitignore) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/PARITY-CLOSEOUT.md](../out/qml-shell/PARITY-CLOSEOUT.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/REPORT.md](../out/qml-shell/REPORT.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/REPORT2.md](../out/qml-shell/REPORT2.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/body/body-report.json](../out/qml-shell/body/body-report.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/body/cjk-emoji.png](../out/qml-shell/body/cjk-emoji.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/body/dot.png](../out/qml-shell/body/dot.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/body/harness.qml](../out/qml-shell/body/harness.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/body/hidpi-1.json](../out/qml-shell/body/hidpi-1.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/body/hidpi-2.json](../out/qml-shell/body/hidpi-2.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/body/table.png](../out/qml-shell/body/table.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/body/theme-dark.png](../out/qml-shell/body/theme-dark.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/body/theme-light.png](../out/qml-shell/body/theme-light.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/dist-run.log](../out/qml-shell/dist-run.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/dist-shot.png](../out/qml-shell/dist-shot.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/dom/chat.json](../out/qml-shell/dom/chat.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/dom/ctx-menu.json](../out/qml-shell/dom/ctx-menu.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/dom/dark-chat.json](../out/qml-shell/dom/dark-chat.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/dom/delete-confirm.json](../out/qml-shell/dom/delete-confirm.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/dom/empty.json](../out/qml-shell/dom/empty.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/dom/focus-composer.json](../out/qml-shell/dom/focus-composer.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/dom/hover-thread.json](../out/qml-shell/dom/hover-thread.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/dom/long-mid.json](../out/qml-shell/dom/long-mid.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/dom/model-picker.json](../out/qml-shell/dom/model-picker.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/dom/search-none.json](../out/qml-shell/dom/search-none.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/dom/search-open.json](../out/qml-shell/dom/search-open.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/dom/search-results.json](../out/qml-shell/dom/search-results.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/dom/settings-general.json](../out/qml-shell/dom/settings-general.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/logs/deva-pages-2024.log](../out/qml-shell/logs/deva-pages-2024.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/logs/pytest-after-slots.log](../out/qml-shell/logs/pytest-after-slots.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/logs/pytest-baseline.log](../out/qml-shell/logs/pytest-baseline.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/logs/pytest-seg1.log](../out/qml-shell/logs/pytest-seg1.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/logs/rebuild-2021.log](../out/qml-shell/logs/rebuild-2021.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/logs/regress-1.log](../out/qml-shell/logs/regress-1.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/logs/regress-2.log](../out/qml-shell/logs/regress-2.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/logs/regress-3.log](../out/qml-shell/logs/regress-3.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/packaged/REPORT.md](../out/qml-shell/packaged/REPORT.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/packaged/mutate-style.log](../out/qml-shell/packaged/mutate-style.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/packaged/mutate-style.sh](../out/qml-shell/packaged/mutate-style.sh) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/packaged/mutate.log](../out/qml-shell/packaged/mutate.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/packaged/mutate.sh](../out/qml-shell/packaged/mutate.sh) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/packaged/mutation-build.log](../out/qml-shell/packaged/mutation-build.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/packaged/probe_qml_prune.py](../out/qml-shell/packaged/probe_qml_prune.py) | 在真实 wheel 解包树上跑 prune，并用被裁后的 PySide6 真加载 Main.qml。 | 随对应职责变更维护 |
| [out/qml-shell/packaged/probe_style.py](../out/qml-shell/packaged/probe_style.py) | 问真实 Qt：不设 QT_QUICK_CONTROLS_STYLE 时，它到底挑哪个样式模块。 | 随对应职责变更维护 |
| [out/qml-shell/packaged/pytest.log](../out/qml-shell/packaged/pytest.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/packaged/run-packaged.sh](../out/qml-shell/packaged/run-packaged.sh) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/packaged/run.log](../out/qml-shell/packaged/run.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/packaged/shot.png](../out/qml-shell/packaged/shot.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/chat/diff.png](../out/qml-shell/parity/chat/diff.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/chat/original.png](../out/qml-shell/parity/chat/original.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/chat/qml.png](../out/qml-shell/parity/chat/qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/ctx-menu/diff.png](../out/qml-shell/parity/ctx-menu/diff.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/ctx-menu/original.png](../out/qml-shell/parity/ctx-menu/original.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/ctx-menu/qml.png](../out/qml-shell/parity/ctx-menu/qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/dark-chat/diff.png](../out/qml-shell/parity/dark-chat/diff.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/dark-chat/original.png](../out/qml-shell/parity/dark-chat/original.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/dark-chat/qml.png](../out/qml-shell/parity/dark-chat/qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/delete-confirm/diff.png](../out/qml-shell/parity/delete-confirm/diff.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/delete-confirm/original.png](../out/qml-shell/parity/delete-confirm/original.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/delete-confirm/qml.png](../out/qml-shell/parity/delete-confirm/qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/empty/diff.png](../out/qml-shell/parity/empty/diff.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/empty/original.png](../out/qml-shell/parity/empty/original.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/empty/qml.png](../out/qml-shell/parity/empty/qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/first-run/diff.png](../out/qml-shell/parity/first-run/diff.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/first-run/original.png](../out/qml-shell/parity/first-run/original.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/first-run/qml.png](../out/qml-shell/parity/first-run/qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/focus-composer/diff.png](../out/qml-shell/parity/focus-composer/diff.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/focus-composer/original.png](../out/qml-shell/parity/focus-composer/original.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/focus-composer/qml.png](../out/qml-shell/parity/focus-composer/qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/hover-thread/diff.png](../out/qml-shell/parity/hover-thread/diff.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/hover-thread/original.png](../out/qml-shell/parity/hover-thread/original.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/hover-thread/qml.png](../out/qml-shell/parity/hover-thread/qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/long-bottom/diff.png](../out/qml-shell/parity/long-bottom/diff.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/long-bottom/original.png](../out/qml-shell/parity/long-bottom/original.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/long-bottom/qml.png](../out/qml-shell/parity/long-bottom/qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/long-mid/diff.png](../out/qml-shell/parity/long-mid/diff.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/long-mid/original.png](../out/qml-shell/parity/long-mid/original.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/long-mid/qml.png](../out/qml-shell/parity/long-mid/qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/model-picker/diff.png](../out/qml-shell/parity/model-picker/diff.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/model-picker/original.png](../out/qml-shell/parity/model-picker/original.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/model-picker/qml.png](../out/qml-shell/parity/model-picker/qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/numbers-fuzz.tsv](../out/qml-shell/parity/numbers-fuzz.tsv) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/numbers.tsv](../out/qml-shell/parity/numbers.tsv) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/search-none/diff.png](../out/qml-shell/parity/search-none/diff.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/search-none/original.png](../out/qml-shell/parity/search-none/original.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/search-none/qml.png](../out/qml-shell/parity/search-none/qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/search-open/diff.png](../out/qml-shell/parity/search-open/diff.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/search-open/original.png](../out/qml-shell/parity/search-open/original.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/search-open/qml.png](../out/qml-shell/parity/search-open/qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/search-results/diff.png](../out/qml-shell/parity/search-results/diff.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/search-results/original.png](../out/qml-shell/parity/search-results/original.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/search-results/qml.png](../out/qml-shell/parity/search-results/qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/settings-about/diff.png](../out/qml-shell/parity/settings-about/diff.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/settings-about/original.png](../out/qml-shell/parity/settings-about/original.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/settings-about/qml.png](../out/qml-shell/parity/settings-about/qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/settings-extensions/diff.png](../out/qml-shell/parity/settings-extensions/diff.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/settings-extensions/original.png](../out/qml-shell/parity/settings-extensions/original.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/settings-extensions/qml.png](../out/qml-shell/parity/settings-extensions/qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/settings-general/diff.png](../out/qml-shell/parity/settings-general/diff.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/settings-general/original.png](../out/qml-shell/parity/settings-general/original.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/settings-general/qml.png](../out/qml-shell/parity/settings-general/qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/settings-models/diff.png](../out/qml-shell/parity/settings-models/diff.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/settings-models/original.png](../out/qml-shell/parity/settings-models/original.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/parity/settings-models/qml.png](../out/qml-shell/parity/settings-models/qml.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/pytest-step1.log](../out/qml-shell/pytest-step1.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/pytest.log](../out/qml-shell/pytest.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/pytest2.log](../out/qml-shell/pytest2.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/run.log](../out/qml-shell/run.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/run.sh](../out/qml-shell/run.sh) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/run2.log](../out/qml-shell/run2.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/run2.sh](../out/qml-shell/run2.sh) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/seed_home.py](../out/qml-shell/seed_home.py) | 为 QML 壳准备一份真实数据目录（只写目标目录，不碰默认 home）。 | 随对应职责变更维护 |
| [out/qml-shell/shell-run.log](../out/qml-shell/shell-run.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/shell-run.png](../out/qml-shell/shell-run.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/shot-empty.png](../out/qml-shell/shot-empty.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/shot-plain.png](../out/qml-shell/shot-plain.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/shot-real.png](../out/qml-shell/shot-real.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/shot-turn.png](../out/qml-shell/shot-turn.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qml-shell/shot.png](../out/qml-shell/shot.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/REPORT.md](../out/qwebengine-remove/REPORT.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/appearance-before-after.log](../out/qwebengine-remove/logs/appearance-before-after.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/ast-import-recheck-final.txt](../out/qwebengine-remove/logs/ast-import-recheck-final.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/build-after.log](../out/qwebengine-remove/logs/build-after.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/build-after2.log](../out/qwebengine-remove/logs/build-after2.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/build-baseline-repro.log](../out/qwebengine-remove/logs/build-baseline-repro.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/build-final.log](../out/qwebengine-remove/logs/build-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/build-final2.log](../out/qwebengine-remove/logs/build-final2.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/build-final3.log](../out/qwebengine-remove/logs/build-final3.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/dead-instructions-final.txt](../out/qwebengine-remove/logs/dead-instructions-final.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/deleted-test-counts.log](../out/qwebengine-remove/logs/deleted-test-counts.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/dist-webengine-before.txt](../out/qwebengine-remove/logs/dist-webengine-before.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/du-after-final.txt](../out/qwebengine-remove/logs/du-after-final.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/du-after.txt](../out/qwebengine-remove/logs/du-after.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/du-before-repro.txt](../out/qwebengine-remove/logs/du-before-repro.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/du-before.txt](../out/qwebengine-remove/logs/du-before.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/du-recheck.log](../out/qwebengine-remove/logs/du-recheck.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/essentials-import-proof.log](../out/qwebengine-remove/logs/essentials-import-proof.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/essentials-launch-current.log](../out/qwebengine-remove/logs/essentials-launch-current.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/essentials-launch-py313.log](../out/qwebengine-remove/logs/essentials-launch-py313.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/essentials-launch.log](../out/qwebengine-remove/logs/essentials-launch.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/essentials-modules-proof.log](../out/qwebengine-remove/logs/essentials-modules-proof.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/essentials-qml-modules.log](../out/qwebengine-remove/logs/essentials-qml-modules.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/final-essentials-launch.log](../out/qwebengine-remove/logs/final-essentials-launch.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/final-packaged-launch.log](../out/qwebengine-remove/logs/final-packaged-launch.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/final-packaged-launch2.log](../out/qwebengine-remove/logs/final-packaged-launch2.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/final-source-launch.log](../out/qwebengine-remove/logs/final-source-launch.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/final-source-launch2.log](../out/qwebengine-remove/logs/final-source-launch2.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/final-source-launch3.log](../out/qwebengine-remove/logs/final-source-launch3.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/grep-canonical-after.txt](../out/qwebengine-remove/logs/grep-canonical-after.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/grep-canonical-final-classified.txt](../out/qwebengine-remove/logs/grep-canonical-final-classified.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/grep-canonical-final.txt](../out/qwebengine-remove/logs/grep-canonical-final.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/grep-canonical-reclassified.txt](../out/qwebengine-remove/logs/grep-canonical-reclassified.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/grep-residue-after.txt](../out/qwebengine-remove/logs/grep-residue-after.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/grep-residue-before.txt](../out/qwebengine-remove/logs/grep-residue-before.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/pin-diff.log](../out/qwebengine-remove/logs/pin-diff.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/proof-no-webengine-final.log](../out/qwebengine-remove/logs/proof-no-webengine-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/proof-no-webengine-final2.log](../out/qwebengine-remove/logs/proof-no-webengine-final2.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/proof-no-webengine-imports.log](../out/qwebengine-remove/logs/proof-no-webengine-imports.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/proof-no-webengine.log](../out/qwebengine-remove/logs/proof-no-webengine.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/pypi-all-wheels.log](../out/qwebengine-remove/logs/pypi-all-wheels.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/pypi-essentials-wheels.log](../out/qwebengine-remove/logs/pypi-essentials-wheels.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/pytest-after-final.log](../out/qwebengine-remove/logs/pytest-after-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/pytest-after.log](../out/qwebengine-remove/logs/pytest-after.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/pytest-baseline-authoritative.log](../out/qwebengine-remove/logs/pytest-baseline-authoritative.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/pytest-before-final.log](../out/qwebengine-remove/logs/pytest-before-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/pytest-before.log](../out/qwebengine-remove/logs/pytest-before.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/pytest-delta-explained.log](../out/qwebengine-remove/logs/pytest-delta-explained.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/pytest-final.log](../out/qwebengine-remove/logs/pytest-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/pytest-head-after-gapA-skips.log](../out/qwebengine-remove/logs/pytest-head-after-gapA-skips.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/pytest-head-after-gapA.log](../out/qwebengine-remove/logs/pytest-head-after-gapA.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/pytest-head-authoritative.log](../out/qwebengine-remove/logs/pytest-head-authoritative.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/pytest-workingtree-first.log](../out/qwebengine-remove/logs/pytest-workingtree-first.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/shots-final.log](../out/qwebengine-remove/logs/shots-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/shots-final2-sizes.log](../out/qwebengine-remove/logs/shots-final2-sizes.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/shots-final2.log](../out/qwebengine-remove/logs/shots-final2.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/shots-final3-sizes.log](../out/qwebengine-remove/logs/shots-final3-sizes.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/shots-final3.log](../out/qwebengine-remove/logs/shots-final3.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/shots-md5-compare.log](../out/qwebengine-remove/logs/shots-md5-compare.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/shots-reltime-diff-explained.txt](../out/qwebengine-remove/logs/shots-reltime-diff-explained.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/wheel-contents.log](../out/qwebengine-remove/logs/wheel-contents.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/wheel-qml-predicates-essentials.log](../out/qwebengine-remove/logs/wheel-qml-predicates-essentials.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/logs/wheel-qml-webengine.log](../out/qwebengine-remove/logs/wheel-qml-webengine.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/shots/chat.png](../out/qwebengine-remove/shots/chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/shots/ctx-menu.png](../out/qwebengine-remove/shots/ctx-menu.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/shots/dark-chat.png](../out/qwebengine-remove/shots/dark-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/shots/delete-confirm.png](../out/qwebengine-remove/shots/delete-confirm.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/shots/empty.png](../out/qwebengine-remove/shots/empty.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/shots/first-run.png](../out/qwebengine-remove/shots/first-run.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/shots/focus-composer.png](../out/qwebengine-remove/shots/focus-composer.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/shots/hover-thread.png](../out/qwebengine-remove/shots/hover-thread.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/shots/long-bottom.png](../out/qwebengine-remove/shots/long-bottom.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/shots/long-mid.png](../out/qwebengine-remove/shots/long-mid.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/shots/model-picker.png](../out/qwebengine-remove/shots/model-picker.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/shots/search-none.png](../out/qwebengine-remove/shots/search-none.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/shots/search-open.png](../out/qwebengine-remove/shots/search-open.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/shots/search-results.png](../out/qwebengine-remove/shots/search-results.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/shots/settings-about.png](../out/qwebengine-remove/shots/settings-about.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/shots/settings-extensions.png](../out/qwebengine-remove/shots/settings-extensions.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/shots/settings-general.png](../out/qwebengine-remove/shots/settings-general.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-remove/shots/settings-models.png](../out/qwebengine-remove/shots/settings-models.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/README.md](../out/qwebengine-verify/README.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/01-grep-all.log](../out/qwebengine-verify/logs/01-grep-all.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/02-ast-imports.log](../out/qwebengine-verify/logs/02-ast-imports.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/03-essentials-imports.log](../out/qwebengine-verify/logs/03-essentials-imports.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/04-essentials-launch.log](../out/qwebengine-verify/logs/04-essentials-launch.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/05-pytest-head.log](../out/qwebengine-verify/logs/05-pytest-head.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/06-pytest-baseline.log](../out/qwebengine-verify/logs/06-pytest-baseline.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/07-dist-webengine-find.log](../out/qwebengine-verify/logs/07-dist-webengine-find.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/08-du-after.txt](../out/qwebengine-verify/logs/08-du-after.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/09-packaged-launch.log](../out/qwebengine-verify/logs/09-packaged-launch.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/10-qml-pages.log](../out/qwebengine-verify/logs/10-qml-pages.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/11-shots-sizes.log](../out/qwebengine-verify/logs/11-shots-sizes.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/12-test-counts-delta.log](../out/qwebengine-verify/logs/12-test-counts-delta.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/13-build-head.log](../out/qwebengine-verify/logs/13-build-head.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/14-ui-env.log](../out/qwebengine-verify/logs/14-ui-env.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/15-dead-instructions.log](../out/qwebengine-verify/logs/15-dead-instructions.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/16-md5-vs-prior.log](../out/qwebengine-verify/logs/16-md5-vs-prior.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/16b-pixel-diff-vs-prior.log](../out/qwebengine-verify/logs/16b-pixel-diff-vs-prior.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/17-pin-diff.log](../out/qwebengine-verify/logs/17-pin-diff.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/18-source-webengine.log](../out/qwebengine-verify/logs/18-source-webengine.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/19-pins.log](../out/qwebengine-verify/logs/19-pins.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/20-ci.log](../out/qwebengine-verify/logs/20-ci.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/21-du-after-build.txt](../out/qwebengine-verify/logs/21-du-after-build.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/22-dist-webengine-find.log](../out/qwebengine-verify/logs/22-dist-webengine-find.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/23-packaged-launch.log](../out/qwebengine-verify/logs/23-packaged-launch.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/24-bridge-callers.log](../out/qwebengine-verify/logs/24-bridge-callers.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/25-build-baseline.log](../out/qwebengine-verify/logs/25-build-baseline.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/26-pytest-skips.log](../out/qwebengine-verify/logs/26-pytest-skips.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/27-extensions-issue.log](../out/qwebengine-verify/logs/27-extensions-issue.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/28-pypi-wheels.log](../out/qwebengine-verify/logs/28-pypi-wheels.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/29-buildtool-refs.log](../out/qwebengine-verify/logs/29-buildtool-refs.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/30-deleted-test-names.log](../out/qwebengine-verify/logs/30-deleted-test-names.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/31-replacement-test-names.log](../out/qwebengine-verify/logs/31-replacement-test-names.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/32-shots-md5.log](../out/qwebengine-verify/logs/32-shots-md5.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/33-replacement-tests.log](../out/qwebengine-verify/logs/33-replacement-tests.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/34-pytest-at-removal-end.log](../out/qwebengine-verify/logs/34-pytest-at-removal-end.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/35-counts-removal-vs-head.log](../out/qwebengine-verify/logs/35-counts-removal-vs-head.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/36-dist-webengine-baseline.log](../out/qwebengine-verify/logs/36-dist-webengine-baseline.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/37-baseline-packaged-launch.log](../out/qwebengine-verify/logs/37-baseline-packaged-launch.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/38-du-before-after.txt](../out/qwebengine-verify/logs/38-du-before-after.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/39-reconcile.log](../out/qwebengine-verify/logs/39-reconcile.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/40-doc-and-env-scan.log](../out/qwebengine-verify/logs/40-doc-and-env-scan.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/41-ci-scan.log](../out/qwebengine-verify/logs/41-ci-scan.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/42-head-dist-inventory.log](../out/qwebengine-verify/logs/42-head-dist-inventory.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/43-stage6-dead-commands.log](../out/qwebengine-verify/logs/43-stage6-dead-commands.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/44-final-scan.log](../out/qwebengine-verify/logs/44-final-scan.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/45-pytest-final.log](../out/qwebengine-verify/logs/45-pytest-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/logs/46-env-facts.log](../out/qwebengine-verify/logs/46-env-facts.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/chat.err](../out/qwebengine-verify/shots/chat.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/chat.out](../out/qwebengine-verify/shots/chat.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/chat.png](../out/qwebengine-verify/shots/chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/ctx-menu.err](../out/qwebengine-verify/shots/ctx-menu.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/ctx-menu.out](../out/qwebengine-verify/shots/ctx-menu.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/ctx-menu.png](../out/qwebengine-verify/shots/ctx-menu.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/dark-chat.err](../out/qwebengine-verify/shots/dark-chat.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/dark-chat.out](../out/qwebengine-verify/shots/dark-chat.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/dark-chat.png](../out/qwebengine-verify/shots/dark-chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/delete-confirm.err](../out/qwebengine-verify/shots/delete-confirm.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/delete-confirm.out](../out/qwebengine-verify/shots/delete-confirm.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/delete-confirm.png](../out/qwebengine-verify/shots/delete-confirm.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/empty.err](../out/qwebengine-verify/shots/empty.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/empty.out](../out/qwebengine-verify/shots/empty.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/empty.png](../out/qwebengine-verify/shots/empty.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/essentials-launch.png](../out/qwebengine-verify/shots/essentials-launch.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/first-run.err](../out/qwebengine-verify/shots/first-run.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/first-run.out](../out/qwebengine-verify/shots/first-run.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/first-run.png](../out/qwebengine-verify/shots/first-run.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/focus-composer.err](../out/qwebengine-verify/shots/focus-composer.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/focus-composer.out](../out/qwebengine-verify/shots/focus-composer.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/focus-composer.png](../out/qwebengine-verify/shots/focus-composer.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/hover-thread.err](../out/qwebengine-verify/shots/hover-thread.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/hover-thread.out](../out/qwebengine-verify/shots/hover-thread.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/hover-thread.png](../out/qwebengine-verify/shots/hover-thread.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/long-bottom.err](../out/qwebengine-verify/shots/long-bottom.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/long-bottom.out](../out/qwebengine-verify/shots/long-bottom.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/long-bottom.png](../out/qwebengine-verify/shots/long-bottom.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/long-mid.err](../out/qwebengine-verify/shots/long-mid.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/long-mid.out](../out/qwebengine-verify/shots/long-mid.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/long-mid.png](../out/qwebengine-verify/shots/long-mid.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/model-picker.err](../out/qwebengine-verify/shots/model-picker.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/model-picker.out](../out/qwebengine-verify/shots/model-picker.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/model-picker.png](../out/qwebengine-verify/shots/model-picker.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/search-none.err](../out/qwebengine-verify/shots/search-none.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/search-none.out](../out/qwebengine-verify/shots/search-none.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/search-none.png](../out/qwebengine-verify/shots/search-none.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/search-open.err](../out/qwebengine-verify/shots/search-open.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/search-open.out](../out/qwebengine-verify/shots/search-open.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/search-open.png](../out/qwebengine-verify/shots/search-open.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/search-results.err](../out/qwebengine-verify/shots/search-results.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/search-results.out](../out/qwebengine-verify/shots/search-results.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/search-results.png](../out/qwebengine-verify/shots/search-results.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/settings-about.err](../out/qwebengine-verify/shots/settings-about.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/settings-about.out](../out/qwebengine-verify/shots/settings-about.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/settings-about.png](../out/qwebengine-verify/shots/settings-about.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/settings-extensions.err](../out/qwebengine-verify/shots/settings-extensions.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/settings-extensions.out](../out/qwebengine-verify/shots/settings-extensions.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/settings-extensions.png](../out/qwebengine-verify/shots/settings-extensions.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/settings-general.err](../out/qwebengine-verify/shots/settings-general.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/settings-general.out](../out/qwebengine-verify/shots/settings-general.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/settings-general.png](../out/qwebengine-verify/shots/settings-general.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/settings-models.err](../out/qwebengine-verify/shots/settings-models.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/settings-models.out](../out/qwebengine-verify/shots/settings-models.out) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/qwebengine-verify/shots/settings-models.png](../out/qwebengine-verify/shots/settings-models.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/rename-ai-upper/post-rename-state.txt](../out/rename-ai-upper/post-rename-state.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/rename-ai-upper/pre-rename-state.txt](../out/rename-ai-upper/pre-rename-state.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/rename-ai-upper/qml-before.png](../out/rename-ai-upper/qml-before.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/rename-ai-upper/qml-run-new-path.log](../out/rename-ai-upper/qml-run-new-path.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/rename-ai-upper/symlink-and-checks.txt](../out/rename-ai-upper/symlink-and-checks.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-chunking/REPORT.md](../out/render-chunking/REPORT.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-chunking/attach_after.log](../out/render-chunking/attach_after.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-chunking/breakdown_after.log](../out/render-chunking/breakdown_after.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-chunking/breakdown_before.log](../out/render-chunking/breakdown_before.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-chunking/chunk_matrix_after.json](../out/render-chunking/chunk_matrix_after.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-chunking/click_after.log](../out/render-chunking/click_after.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-chunking/clicksplit_after.log](../out/render-chunking/clicksplit_after.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-chunking/clicksplit_before.log](../out/render-chunking/clicksplit_before.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-chunking/long-session-bottom.png](../out/render-chunking/long-session-bottom.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-chunking/long-session-mid.png](../out/render-chunking/long-session-mid.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-chunking/long-session-top.png](../out/render-chunking/long-session-top.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-chunking/probe_chunk_matrix.py](../out/render-chunking/probe_chunk_matrix.py) | 分块路径的二维矩阵：轮数 × 分组大小。逐块签名差异 / 块数 / 字符数 / 表格 / 尺寸 / 耗时。 | 随对应职责变更维护 |
| [out/render-chunking/probe_fidelity_chunked.py](../out/render-chunking/probe_fidelity_chunked.py) | 真实渲染路径的保真比对：分块路径（render_markdown 实走）vs 整篇路径。 | 随对应职责变更维护 |
| [out/render-opt2/REPORT.md](../out/render-opt2/REPORT.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt2/ab_alternating.log](../out/render-opt2/ab_alternating.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt2/ab_merge.log](../out/render-opt2/ab_merge.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt2/attach_decisive.log](../out/render-opt2/attach_decisive.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt2/attach_layout.log](../out/render-opt2/attach_layout.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt2/attach_lines.log](../out/render-opt2/attach_lines.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt2/attach_target.log](../out/render-opt2/attach_target.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt2/attach_undo.log](../out/render-opt2/attach_undo.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt2/cell_borders.log](../out/render-opt2/cell_borders.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt2/chunk_sweep.log](../out/render-opt2/chunk_sweep.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt2/click_split.log](../out/render-opt2/click_split.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt2/fidelity_matrix.json](../out/render-opt2/fidelity_matrix.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt2/fidelity_table.json](../out/render-opt2/fidelity_table.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt2/highlight_phase2.log](../out/render-opt2/highlight_phase2.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt2/indep_render.log](../out/render-opt2/indep_render.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt2/probe_ab_alternating.py](../out/render-opt2/probe_ab_alternating.py) | 同进程交替 A/B：旧表格实现 vs 新表格实现，交替渲染同一份 400 轮正文。 | 随对应职责变更维护 |
| [out/render-opt2/probe_ab_merge.py](../out/render-opt2/probe_ab_merge.py) | 交替 A/B：只改行数（once_insert）vs 再把边框并进同一次 setFormat（landed），400 轮。 | 随对应职责变更维护 |
| [out/render-opt2/probe_attach_decisive.py](../out/render-opt2/probe_attach_decisive.py) | 决定性对照：attach 的 endEditBlock 780 ms 是否由目标文档的高亮器造成。 | 随对应职责变更维护 |
| [out/render-opt2/probe_attach_layout.py](../out/render-opt2/probe_attach_layout.py) | attach 的 782 ms 到底是不是 QQuickTextEdit 的整篇排版，能不能分摊。 | 随对应职责变更维护 |
| [out/render-opt2/probe_attach_lines.py](../out/render-opt2/probe_attach_lines.py) | 逐行复刻 BodyDocument.attach，把片段构造也算进去，量「未归因」的 666 ms 在哪。 | 随对应职责变更维护 |
| [out/render-opt2/probe_attach_target.py](../out/render-opt2/probe_attach_target.py) | 确认 attach 的 782 ms「endEditBlock」是不是 QML 文档特有的重排。 | 随对应职责变更维护 |
| [out/render-opt2/probe_attach_undo.py](../out/render-opt2/probe_attach_undo.py) | attach 的 endEditBlock 开销能不能绕开：撤销栈 / 排版触发点 / 文档可见性。 | 随对应职责变更维护 |
| [out/render-opt2/probe_cell_borders.py](../out/render-opt2/probe_cell_borders.py) | `_apply_cell_borders` 拆解：读格式 / 写格式各占多少，能否用预置格式替代读-改-写。 | 随对应职责变更维护 |
| [out/render-opt2/probe_chunk_sweep.py](../out/render-opt2/probe_chunk_sweep.py) | 表格改成一次插满行之后，分块大小是否还该是 50。 | 随对应职责变更维护 |
| [out/render-opt2/probe_highlight_phase2.py](../out/render-opt2/probe_highlight_phase2.py) | 高亮发生在哪一段：在**任何实例构造之前**安装 highlightBlock 计时。 | 随对应职责变更维护 |
| [out/render-opt2/probe_indep_render.py](../out/render-opt2/probe_indep_render.py) | 独立进程整篇渲染计时：每次进程只跑一种实现，3 次取最小。 | 随对应职责变更维护 |
| [out/render-opt2/probe_old_table.py](../out/render-opt2/probe_old_table.py) | 同口径的「改动前」：把旧版表格实现从 git 取出，在进程内换回 ``_Renderer``。 | 随对应职责变更维护 |
| [out/render-opt2/probe_reorder_highlight.py](../out/render-opt2/probe_reorder_highlight.py) | 把高亮从 contentsChange 驱动改成「搬完一次性重高亮」，是否更快且逐项等价。 | 随对应职责变更维护 |
| [out/render-opt2/probe_table_before_after.py](../out/render-opt2/probe_table_before_after.py) | 表格路径改动的「改动前 vs 改动后」逐块保真比对。 | 随对应职责变更维护 |
| [out/render-opt2/probe_table_fast.py](../out/render-opt2/probe_table_fast.py) | 表格路径候选实现的「改动前 / 一次插满行 / 边框只写表格级 / 落地版」四方对照。 | 随对应职责变更维护 |
| [out/render-opt2/probe_table_matrix.py](../out/render-opt2/probe_table_matrix.py) | 表格改动 × 分块分组的交叉保真矩阵（含 RICH 图片资源文档）。 | 随对应职责变更维护 |
| [out/render-opt2/probe_table_scale.py](../out/render-opt2/probe_table_scale.py) | 400 轮规模下，表格改动前/后的整篇渲染耗时（各 5 次取最小）。 | 随对应职责变更维护 |
| [out/render-opt2/probe_tint_switch.py](../out/render-opt2/probe_tint_switch.py) | 切换会话后，代码着色还在不在：数目标文档里 QTextLayout.FormatRange 的覆盖字符。 | 随对应职责变更维护 |
| [out/render-opt2/pytest-baseline.log](../out/render-opt2/pytest-baseline.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt2/pytest.log](../out/render-opt2/pytest.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt2/reorder_highlight.log](../out/render-opt2/reorder_highlight.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt2/shots/long-session-bottom.png](../out/render-opt2/shots/long-session-bottom.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt2/shots/long-session-mid.png](../out/render-opt2/shots/long-session-mid.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt2/shots/long-session-top.png](../out/render-opt2/shots/long-session-top.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt2/sync_breakdown_after_1.json](../out/render-opt2/sync_breakdown_after_1.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt2/sync_breakdown_after_2.json](../out/render-opt2/sync_breakdown_after_2.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt2/sync_breakdown_before_1.json](../out/render-opt2/sync_breakdown_before_1.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt2/sync_breakdown_before_2.json](../out/render-opt2/sync_breakdown_before_2.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt2/table_fast.log](../out/render-opt2/table_fast.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt2/table_scale.log](../out/render-opt2/table_scale.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt2/tint_switch.log](../out/render-opt2/tint_switch.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/REPORT.md](../out/render-opt3/REPORT.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/ab_before_after.log](../out/render-opt3/ab_before_after.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/attribution.log](../out/render-opt3/attribution.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/cell_levels.log](../out/render-opt3/cell_levels.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/cell_reuse.log](../out/render-opt3/cell_reuse.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/click_split_ab.log](../out/render-opt3/click_split_ab.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/dense_groups.log](../out/render-opt3/dense_groups.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/fidelity_matrix.log](../out/render-opt3/fidelity_matrix.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/fidelity_matrix.rerun.log](../out/render-opt3/fidelity_matrix.rerun.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/group_boundary.log](../out/render-opt3/group_boundary.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/group_calib.log](../out/render-opt3/group_calib.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/group_sweep.log](../out/render-opt3/group_sweep.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/hot_fix.log](../out/render-opt3/hot_fix.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/hot_paths.log](../out/render-opt3/hot_paths.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/kind_cost.log](../out/render-opt3/kind_cost.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/kind_fit.log](../out/render-opt3/kind_fit.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/micro_cache.log](../out/render-opt3/micro_cache.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/mutation_check.log](../out/render-opt3/mutation_check.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/mutation_check.rerun.log](../out/render-opt3/mutation_check.rerun.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/mutation_check.sh](../out/render-opt3/mutation_check.sh) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/para_scale.log](../out/render-opt3/para_scale.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/plan_check.log](../out/render-opt3/plan_check.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/plan_noise.log](../out/render-opt3/plan_noise.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/plan_real.log](../out/render-opt3/plan_real.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/plan_variants.log](../out/render-opt3/plan_variants.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/probe_ab_opt3.py](../out/render-opt3/probe_ab_opt3.py) | render-opt3 前后对比：改动前（HEAD 实现）vs 改动后（当前源码）。 | 随对应职责变更维护 |
| [out/render-opt3/probe_attribution.py](../out/render-opt3/probe_attribution.py) | 归因：自适应分组与热路径（缓存 + 表格逐格格式）各贡献多少（2×2 正交）。 | 随对应职责变更维护 |
| [out/render-opt3/probe_cell_levels.py](../out/render-opt3/probe_cell_levels.py) | 表格逐格格式复用到底省多少：HEAD 口径 → 当前源码，逐层拆开。 | 随对应职责变更维护 |
| [out/render-opt3/probe_cell_reuse.py](../out/render-opt3/probe_cell_reuse.py) | 表格逐格格式复用的保真矩阵：HEAD 口径 vs 当前源码，覆盖多种正文与分组。 | 随对应职责变更维护 |
| [out/render-opt3/probe_dense_groups.py](../out/render-opt3/probe_dense_groups.py) | 高密度区间的分组细化：16 / 24 / 32 / 50 在 0.3~0.8 密度上谁更省。 | 随对应职责变更维护 |
| [out/render-opt3/probe_fidelity_matrix.py](../out/render-opt3/probe_fidelity_matrix.py) | 保真矩阵（render-opt3）：轮数 × 分组，含 RICH 图片文档，逐块 + toHtml 比对。 | 随对应职责变更维护 |
| [out/render-opt3/probe_group_boundary.py](../out/render-opt3/probe_group_boundary.py) | 密度 0.31 与 0.44 之间的分组交界：g24 / g32 / g50 谁更快。 | 随对应职责变更维护 |
| [out/render-opt3/probe_group_calib.py](../out/render-opt3/probe_group_calib.py) | 自适应分组的标定：结构密度 × 规模，整篇 vs 若干分组的耗时。 | 随对应职责变更维护 |
| [out/render-opt3/probe_group_sweep.py](../out/render-opt3/probe_group_sweep.py) | 分组大小 × 文档结构 × 规模：只量渲染器（不含 Markdown 解析）。 | 随对应职责变更维护 |
| [out/render-opt3/probe_hot_fix.py](../out/render-opt3/probe_hot_fix.py) | 热路径缓存的可行性验证：只改进程内的方法，量收益、验保真。 | 随对应职责变更维护 |
| [out/render-opt3/probe_hot_paths.py](../out/render-opt3/probe_hot_paths.py) | 渲染器热路径计数与计时：颜色解析 / 字体构造 / 行高换算 / 行内片段。 | 随对应职责变更维护 |
| [out/render-opt3/probe_kind_cost.py](../out/render-opt3/probe_kind_cost.py) | 分种类的二次成本系数：表格 / 代码 / 引用 / h2 横线各值多少。 | 随对应职责变更维护 |
| [out/render-opt3/probe_kind_fit.py](../out/render-opt3/probe_kind_fit.py) | 结构性插入的二次系数：按种类，用两个规模直接拟合。 | 随对应职责变更维护 |
| [out/render-opt3/probe_micro_cache.py](../out/render-opt3/probe_micro_cache.py) | 缓存候选的微基准：颜色解析 / 字体构造 / 行高换算。 | 随对应职责变更维护 |
| [out/render-opt3/probe_old_opt3.py](../out/render-opt3/probe_old_opt3.py) | 把 render-opt3 改动前的实现装回进程内（源码不动），供 A/B 的 BEFORE 口径使用。 | 随对应职责变更维护 |
| [out/render-opt3/probe_para_scale.py](../out/render-opt3/probe_para_scale.py) | 纯段落文档 vs 结构密集文档：整篇路径与分块路径的耗时随规模怎么变。 | 随对应职责变更维护 |
| [out/render-opt3/probe_plan_check.py](../out/render-opt3/probe_plan_check.py) | 判据复核：把 ``_chunk_plan`` 的决定与逐档实测的最优值逐条对照。 | 随对应职责变更维护 |
| [out/render-opt3/probe_plan_noise.py](../out/render-opt3/probe_plan_noise.py) | 同一配置重复渲染的抖动：给 ``probe_plan_check`` 的绝对容差找依据。 | 随对应职责变更维护 |
| [out/render-opt3/probe_plan_real.py](../out/render-opt3/probe_plan_real.py) | 判据在「真实正文」上的抽查：用会话存储里的真实 Markdown 复核密度与分组。 | 随对应职责变更维护 |
| [out/render-opt3/probe_plan_variants.py](../out/render-opt3/probe_plan_variants.py) | 用 ``probe_plan_check.py`` 已测出的逐档耗时表，扫一遍判据常量组合。 | 随对应职责变更维护 |
| [out/render-opt3/probe_quadratic.py](../out/render-opt3/probe_quadratic.py) | 纯段落 vs 结构密集：整篇路径的规模指数，以及分块在什么规模上才「回本」。 | 随对应职责变更维护 |
| [out/render-opt3/probe_real_group.py](../out/render-opt3/probe_real_group.py) | 真实 400 轮会话正文上的分组对比：g16 / g24 / g32 / g50 / 整篇。 | 随对应职责变更维护 |
| [out/render-opt3/probe_rest_paths.py](../out/render-opt3/probe_rest_paths.py) | 剩余路径（代码块 / hairline / 段落与 inline）还有没有可省的重复工作。 | 随对应职责变更维护 |
| [out/render-opt3/probe_shell_ab.py](../out/render-opt3/probe_shell_ab.py) | 壳内 A/B：同一份 Main.qml、同一个窗口，量「改动前」与「改动后」的 openSession。 | 随对应职责变更维护 |
| [out/render-opt3/probe_shell_groups.py](../out/render-opt3/probe_shell_groups.py) | 壳内分组标定：自适应 vs 固定 24 / 固定 50，长/短会话分开报。 | 随对应职责变更维护 |
| [out/render-opt3/pytest-baseline.log](../out/render-opt3/pytest-baseline.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/pytest.log](../out/render-opt3/pytest.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/quadratic.log](../out/render-opt3/quadratic.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/real_group.log](../out/render-opt3/real_group.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/rest_paths.log](../out/render-opt3/rest_paths.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/rest_paths.rerun.log](../out/render-opt3/rest_paths.rerun.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/shell_ab.log](../out/render-opt3/shell_ab.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/shell_groups.log](../out/render-opt3/shell_groups.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/shell_groups.prev.log](../out/render-opt3/shell_groups.prev.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/shell_groups.run1.log](../out/render-opt3/shell_groups.run1.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/shot.log](../out/render-opt3/shot.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/shot.rerun.log](../out/render-opt3/shot.rerun.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/shots/long-session-bottom.png](../out/render-opt3/shots/long-session-bottom.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/shots/long-session-mid.png](../out/render-opt3/shots/long-session-mid.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt3/shots/long-session-top.png](../out/render-opt3/shots/long-session-top.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/REPORT.md](../out/render-opt4/REPORT.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/attach_defer.log](../out/render-opt4/attach_defer.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/attach_defer_formal_r0_base.png](../out/render-opt4/attach_defer_formal_r0_base.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/attach_defer_formal_r0_nolayout.png](../out/render-opt4/attach_defer_formal_r0_nolayout.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/attach_defer_formal_r0_nosignal.png](../out/render-opt4/attach_defer_formal_r0_nosignal.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/attach_defer_formal_r1_base.png](../out/render-opt4/attach_defer_formal_r1_base.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/attach_defer_formal_r1_nolayout.png](../out/render-opt4/attach_defer_formal_r1_nolayout.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/attach_defer_formal_r1_nosignal.png](../out/render-opt4/attach_defer_formal_r1_nosignal.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/attach_defer_formal_r2_base.png](../out/render-opt4/attach_defer_formal_r2_base.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/attach_defer_formal_r2_nolayout.png](../out/render-opt4/attach_defer_formal_r2_nolayout.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/attach_defer_formal_r2_nosignal.png](../out/render-opt4/attach_defer_formal_r2_nosignal.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/attach_replace.log](../out/render-opt4/attach_replace.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/attach_replace.smoke.log](../out/render-opt4/attach_replace.smoke.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/attach_replace.smoke2.log](../out/render-opt4/attach_replace.smoke2.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/attach_replace_formal_r0_insert.png](../out/render-opt4/attach_replace_formal_r0_insert.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/attach_replace_formal_r0_replace.png](../out/render-opt4/attach_replace_formal_r0_replace.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/attach_replace_formal_r1_insert.png](../out/render-opt4/attach_replace_formal_r1_insert.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/attach_replace_formal_r1_replace.png](../out/render-opt4/attach_replace_formal_r1_replace.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/attach_replace_formal_r2_insert.png](../out/render-opt4/attach_replace_formal_r2_insert.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/attach_replace_formal_r2_replace.png](../out/render-opt4/attach_replace_formal_r2_replace.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/attach_replace_formal_r3_insert.png](../out/render-opt4/attach_replace_formal_r3_insert.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/attach_replace_formal_r3_replace.png](../out/render-opt4/attach_replace_formal_r3_replace.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/attach_replace_formal_r4_insert.png](../out/render-opt4/attach_replace_formal_r4_insert.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/attach_replace_formal_r4_replace.png](../out/render-opt4/attach_replace_formal_r4_replace.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/attach_replace_formal_r4_replace_nohl.png](../out/render-opt4/attach_replace_formal_r4_replace_nohl.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/crops/code_hl_2x.png](../out/render-opt4/crops/code_hl_2x.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/crops/code_nohl_2x.png](../out/render-opt4/crops/code_nohl_2x.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/crops/r4_insert.png](../out/render-opt4/crops/r4_insert.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/crops/r4_nohl.png](../out/render-opt4/crops/r4_nohl.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/crops/r4_replace.png](../out/render-opt4/crops/r4_replace.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/fidelity_matrix.log](../out/render-opt4/fidelity_matrix.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/fidelity_matrix.rerun.log](../out/render-opt4/fidelity_matrix.rerun.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/probe_attach_defer.py](../out/render-opt4/probe_attach_defer.py) | attach 候选 B：排版预算 / 延迟提交，能否削减同步段。 | 随对应职责变更维护 |
| [out/render-opt4/probe_attach_replace.py](../out/render-opt4/probe_attach_replace.py) | attach 候选 A 正式探针：整篇替换（``setTextDocument``）vs 现行 ``insertFragment``。 | 随对应职责变更维护 |
| [out/render-opt4/probe_render_residual.py](../out/render-opt4/probe_render_residual.py) | `body_render` 里「parse + render_blocks」之外那 ~170 ms 到底是谁。 | 随对应职责变更维护 |
| [out/render-opt4/probe_sync_split.py](../out/render-opt4/probe_sync_split.py) | 壳内 400 轮长会话 `openSession` 同步段的构成：读盘 / 渲染 / attach / 发布。 | 随对应职责变更维护 |
| [out/render-opt4/pytest.log](../out/render-opt4/pytest.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/pytest.rerun.log](../out/render-opt4/pytest.rerun.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/render_residual.log](../out/render-opt4/render_residual.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/shot.log](../out/render-opt4/shot.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/shots/long-session-bottom.png](../out/render-opt4/shots/long-session-bottom.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/shots/long-session-mid.png](../out/render-opt4/shots/long-session-mid.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/shots/long-session-top.png](../out/render-opt4/shots/long-session-top.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/render-opt4/summarize_fidelity.py](../out/render-opt4/summarize_fidelity.py) | 代码模块 summarize_fidelity | 随对应职责变更维护 |
| [out/render-opt4/sync_split.log](../out/render-opt4/sync_split.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/E1-E3.md](../out/residual-20261123/E1-E3.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/E4.md](../out/residual-20261123/E4.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/E5.md](../out/residual-20261123/E5.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/LONG-MID.md](../out/residual-20261123/LONG-MID.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/MODALS.md](../out/residual-20261123/MODALS.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/body_layout_probe.py](../out/residual-20261123/body_layout_probe.py) | Inspect actual rendered blocks/line boxes, retaining source and target evidence. | 随对应职责变更维护 |
| [out/residual-20261123/commits.json](../out/residual-20261123/commits.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/e13/bands.md](../out/residual-20261123/e13/bands.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/e13/layout-summary.log](../out/residual-20261123/e13/layout-summary.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/e13/layout.err](../out/residual-20261123/e13/layout.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/e13/layout.json](../out/residual-20261123/e13/layout.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/e13/reference-dom-excerpt.json](../out/residual-20261123/e13/reference-dom-excerpt.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/e4/chat.log](../out/residual-20261123/e4/chat.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/e4/chat.png](../out/residual-20261123/e4/chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/e4/chat.rc](../out/residual-20261123/e4/chat.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/e4/image-object-contract.log](../out/residual-20261123/e4/image-object-contract.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/e4/metrics.json](../out/residual-20261123/e4/metrics.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/e4/plaintext.log](../out/residual-20261123/e4/plaintext.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/e4/runtime.log](../out/residual-20261123/e4/runtime.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/e4/runtime.rc](../out/residual-20261123/e4/runtime.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/e4/search-none.log](../out/residual-20261123/e4/search-none.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/e4/search-none.png](../out/residual-20261123/e4/search-none.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/e4/search-none.rc](../out/residual-20261123/e4/search-none.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/e4/summary.log](../out/residual-20261123/e4/summary.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/e4/tests.log](../out/residual-20261123/e4/tests.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/e4/tests.rc](../out/residual-20261123/e4/tests.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/e5/measure.err](../out/residual-20261123/e5/measure.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/e5/metrics.json](../out/residual-20261123/e5/metrics.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/e5/runtime.log](../out/residual-20261123/e5/runtime.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/e5/runtime.rc](../out/residual-20261123/e5/runtime.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/e5/summary.log](../out/residual-20261123/e5/summary.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/logs/deva-body-css.log](../out/residual-20261123/logs/deva-body-css.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/logs/deva-head.log](../out/residual-20261123/logs/deva-head.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/logs/deva-markdown.log](../out/residual-20261123/logs/deva-markdown.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/logs/final-verification.log](../out/residual-20261123/logs/final-verification.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/logs/head.log](../out/residual-20261123/logs/head.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/logs/incoming-change.log](../out/residual-20261123/logs/incoming-change.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/logs/pre-report-status.log](../out/residual-20261123/logs/pre-report-status.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/logs/precommit-verification.log](../out/residual-20261123/logs/precommit-verification.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/logs/probe-source-hashes.log](../out/residual-20261123/logs/probe-source-hashes.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/logs/product-final-check.log](../out/residual-20261123/logs/product-final-check.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/logs/product-final-stat.log](../out/residual-20261123/logs/product-final-stat.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/logs/remote.log](../out/residual-20261123/logs/remote.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/logs/status.log](../out/residual-20261123/logs/status.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/logs/url-source.log](../out/residual-20261123/logs/url-source.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/long-mid/after.json](../out/residual-20261123/long-mid/after.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/long-mid/after.log](../out/residual-20261123/long-mid/after.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/long-mid/after.png](../out/residual-20261123/long-mid/after.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/long-mid/after.rc](../out/residual-20261123/long-mid/after.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/long-mid/before.json](../out/residual-20261123/long-mid/before.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/long-mid/before.log](../out/residual-20261123/long-mid/before.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/long-mid/before.png](../out/residual-20261123/long-mid/before.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/long-mid/before.rc](../out/residual-20261123/long-mid/before.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/long-mid/change.patch](../out/residual-20261123/long-mid/change.patch) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/long-mid/regression-manifest.log](../out/residual-20261123/long-mid/regression-manifest.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/long-mid/summary.log](../out/residual-20261123/long-mid/summary.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/long-mid/test-after.log](../out/residual-20261123/long-mid/test-after.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/long-mid/test-after.rc](../out/residual-20261123/long-mid/test-after.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/long-mid/test-baseline-combination.log](../out/residual-20261123/long-mid/test-baseline-combination.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/long-mid/test-baseline-combination.rc](../out/residual-20261123/long-mid/test-baseline-combination.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/long-mid/test-before.log](../out/residual-20261123/long-mid/test-before.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/long-mid/test-before.rc](../out/residual-20261123/long-mid/test-before.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/long-mid/test-combination-rerun.log](../out/residual-20261123/long-mid/test-combination-rerun.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/long-mid/test-combination-rerun.rc](../out/residual-20261123/long-mid/test-combination-rerun.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/long-mid/test-full.log](../out/residual-20261123/long-mid/test-full.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/long-mid/test-full.rc](../out/residual-20261123/long-mid/test-full.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/long-mid/test-scroll-baseline.log](../out/residual-20261123/long-mid/test-scroll-baseline.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/long-mid/test-scroll-baseline.rc](../out/residual-20261123/long-mid/test-scroll-baseline.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/long-mid/test-scroll.log](../out/residual-20261123/long-mid/test-scroll.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/long-mid/test-scroll.rc](../out/residual-20261123/long-mid/test-scroll.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/long-mid/test-shell.log](../out/residual-20261123/long-mid/test-shell.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/long-mid/test-shell.rc](../out/residual-20261123/long-mid/test-shell.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/long-mid/test-sidebar.log](../out/residual-20261123/long-mid/test-sidebar.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/long-mid/test-sidebar.rc](../out/residual-20261123/long-mid/test-sidebar.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/measure_page.py](../out/residual-20261123/measure_page.py) | Measure a fresh page against the tracked deva reference; no image mutation. | 随对应职责变更维护 |
| [out/residual-20261123/modal/about-after.json](../out/residual-20261123/modal/about-after.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/about-after.log](../out/residual-20261123/modal/about-after.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/about-after.rc](../out/residual-20261123/modal/about-after.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/change.patch](../out/residual-20261123/modal/change.patch) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/delete-confirm-metrics.err](../out/residual-20261123/modal/delete-confirm-metrics.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/delete-confirm-metrics.json](../out/residual-20261123/modal/delete-confirm-metrics.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/delete-confirm-metrics.rc](../out/residual-20261123/modal/delete-confirm-metrics.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/delete-confirm.log](../out/residual-20261123/modal/delete-confirm.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/delete-confirm.png](../out/residual-20261123/modal/delete-confirm.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/delete-confirm.rc](../out/residual-20261123/modal/delete-confirm.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/deva-about-source-index.log](../out/residual-20261123/modal/deva-about-source-index.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/deva-about-source.log](../out/residual-20261123/modal/deva-about-source.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/deva-pane-css.log](../out/residual-20261123/modal/deva-pane-css.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/final-full.log](../out/residual-20261123/modal/final-full.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/final-full.rc](../out/residual-20261123/modal/final-full.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/final-regression-manifest.log](../out/residual-20261123/modal/final-regression-manifest.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/final-summary.log](../out/residual-20261123/modal/final-summary.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/fixes-summary.log](../out/residual-20261123/modal/fixes-summary.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/general-after.json](../out/residual-20261123/modal/general-after.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/general-after.log](../out/residual-20261123/modal/general-after.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/general-after.rc](../out/residual-20261123/modal/general-after.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/metrics.err](../out/residual-20261123/modal/metrics.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/metrics.json](../out/residual-20261123/modal/metrics.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/regions-summary.log](../out/residual-20261123/modal/regions-summary.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/regions.err](../out/residual-20261123/modal/regions.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/regions.json](../out/residual-20261123/modal/regions.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-about-after.png](../out/residual-20261123/modal/settings-about-after.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-about-final.json](../out/residual-20261123/modal/settings-about-final.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-about-final.log](../out/residual-20261123/modal/settings-about-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-about-final.png](../out/residual-20261123/modal/settings-about-final.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-about-final.rc](../out/residual-20261123/modal/settings-about-final.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-about-metrics.err](../out/residual-20261123/modal/settings-about-metrics.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-about-metrics.json](../out/residual-20261123/modal/settings-about-metrics.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-about-metrics.rc](../out/residual-20261123/modal/settings-about-metrics.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-about.log](../out/residual-20261123/modal/settings-about.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-about.png](../out/residual-20261123/modal/settings-about.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-about.rc](../out/residual-20261123/modal/settings-about.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-extensions-final.json](../out/residual-20261123/modal/settings-extensions-final.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-extensions-final.log](../out/residual-20261123/modal/settings-extensions-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-extensions-final.png](../out/residual-20261123/modal/settings-extensions-final.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-extensions-final.rc](../out/residual-20261123/modal/settings-extensions-final.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-extensions-metrics.err](../out/residual-20261123/modal/settings-extensions-metrics.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-extensions-metrics.json](../out/residual-20261123/modal/settings-extensions-metrics.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-extensions-metrics.rc](../out/residual-20261123/modal/settings-extensions-metrics.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-extensions.log](../out/residual-20261123/modal/settings-extensions.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-extensions.png](../out/residual-20261123/modal/settings-extensions.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-extensions.rc](../out/residual-20261123/modal/settings-extensions.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-general-after.png](../out/residual-20261123/modal/settings-general-after.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-general-final.json](../out/residual-20261123/modal/settings-general-final.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-general-final.log](../out/residual-20261123/modal/settings-general-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-general-final.png](../out/residual-20261123/modal/settings-general-final.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-general-final.rc](../out/residual-20261123/modal/settings-general-final.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-general-metrics.err](../out/residual-20261123/modal/settings-general-metrics.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-general-metrics.json](../out/residual-20261123/modal/settings-general-metrics.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-general-metrics.rc](../out/residual-20261123/modal/settings-general-metrics.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-general.log](../out/residual-20261123/modal/settings-general.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-general.png](../out/residual-20261123/modal/settings-general.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-general.rc](../out/residual-20261123/modal/settings-general.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-models-metrics.err](../out/residual-20261123/modal/settings-models-metrics.err) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-models-metrics.json](../out/residual-20261123/modal/settings-models-metrics.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-models-metrics.rc](../out/residual-20261123/modal/settings-models-metrics.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-models.log](../out/residual-20261123/modal/settings-models.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-models.png](../out/residual-20261123/modal/settings-models.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/settings-models.rc](../out/residual-20261123/modal/settings-models.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/summary.log](../out/residual-20261123/modal/summary.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/test-before.log](../out/residual-20261123/modal/test-before.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/test-before.rc](../out/residual-20261123/modal/test-before.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/tests-final.log](../out/residual-20261123/modal/tests-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/tests-final.rc](../out/residual-20261123/modal/tests-final.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/tests.log](../out/residual-20261123/modal/tests.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/tests.rc](../out/residual-20261123/modal/tests.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/title-bbox.log](../out/residual-20261123/modal/title-bbox.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/title-final-bbox.log](../out/residual-20261123/modal/title-final-bbox.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/title-tests.log](../out/residual-20261123/modal/title-tests.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal/title-tests.rc](../out/residual-20261123/modal/title-tests.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/modal_probe.py](../out/residual-20261123/modal_probe.py) | Separate modal interior high deltas from flat fills and nearby edge matches. | 随对应职责变更维护 |
| [out/residual-20261123/modal_regions.py](../out/residual-20261123/modal_regions.py) | 代码模块 modal_regions | 随对应职责变更维护 |
| [out/residual-20261123/receipts/e13-push.log](../out/residual-20261123/receipts/e13-push.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/receipts/e13-push.rc](../out/residual-20261123/receipts/e13-push.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/receipts/e13-remote.log](../out/residual-20261123/receipts/e13-remote.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/receipts/e4-push.log](../out/residual-20261123/receipts/e4-push.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/receipts/e4-push.rc](../out/residual-20261123/receipts/e4-push.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/receipts/e4-remote.log](../out/residual-20261123/receipts/e4-remote.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/receipts/e5-correction-push.log](../out/residual-20261123/receipts/e5-correction-push.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/receipts/e5-correction-push.rc](../out/residual-20261123/receipts/e5-correction-push.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/receipts/e5-correction-remote.log](../out/residual-20261123/receipts/e5-correction-remote.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/receipts/e5-push.log](../out/residual-20261123/receipts/e5-push.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/receipts/e5-push.rc](../out/residual-20261123/receipts/e5-push.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/receipts/e5-remote.log](../out/residual-20261123/receipts/e5-remote.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/receipts/long-push.log](../out/residual-20261123/receipts/long-push.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/receipts/long-push.rc](../out/residual-20261123/receipts/long-push.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/receipts/long-remote.log](../out/residual-20261123/receipts/long-remote.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/receipts/modal-push.log](../out/residual-20261123/receipts/modal-push.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/receipts/modal-push.rc](../out/residual-20261123/receipts/modal-push.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/residual-20261123/receipts/modal-remote.log](../out/residual-20261123/receipts/modal-remote.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/E1.md](../out/retest-20261123/E1.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/E3.md](../out/retest-20261123/E3.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/E4.md](../out/retest-20261123/E4.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/E5.md](../out/retest-20261123/E5.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/delete-confirm.md](../out/retest-20261123/delete-confirm.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/baseline.log](../out/retest-20261123/logs/baseline.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/branch.log](../out/retest-20261123/logs/branch.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/compare-fresh.log](../out/retest-20261123/logs/compare-fresh.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/compare-normalized.log](../out/retest-20261123/logs/compare-normalized.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/config.log](../out/retest-20261123/logs/config.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/current-chat.log](../out/retest-20261123/logs/current-chat.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/current-chat.rc](../out/retest-20261123/logs/current-chat.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/current-delete-confirm.log](../out/retest-20261123/logs/current-delete-confirm.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/current-delete-confirm.rc](../out/retest-20261123/logs/current-delete-confirm.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/current-long-bottom.log](../out/retest-20261123/logs/current-long-bottom.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/current-long-bottom.rc](../out/retest-20261123/logs/current-long-bottom.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/current-long-mid.log](../out/retest-20261123/logs/current-long-mid.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/current-long-mid.rc](../out/retest-20261123/logs/current-long-mid.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/current-search-none.log](../out/retest-20261123/logs/current-search-none.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/current-search-none.rc](../out/retest-20261123/logs/current-search-none.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/current-settings-about.log](../out/retest-20261123/logs/current-settings-about.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/current-settings-about.rc](../out/retest-20261123/logs/current-settings-about.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/current-settings-extensions.log](../out/retest-20261123/logs/current-settings-extensions.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/current-settings-extensions.rc](../out/retest-20261123/logs/current-settings-extensions.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/current-settings-general.log](../out/retest-20261123/logs/current-settings-general.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/current-settings-general.rc](../out/retest-20261123/logs/current-settings-general.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/current-settings-models.log](../out/retest-20261123/logs/current-settings-models.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/current-settings-models.rc](../out/retest-20261123/logs/current-settings-models.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/current-summary.log](../out/retest-20261123/logs/current-summary.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/failure.log](../out/retest-20261123/logs/failure.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/fixture.log](../out/retest-20261123/logs/fixture.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/git-status-initial.log](../out/retest-20261123/logs/git-status-initial.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/history.log](../out/retest-20261123/logs/history.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/isolated-failure.log](../out/retest-20261123/logs/isolated-failure.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/line-attribution.log](../out/retest-20261123/logs/line-attribution.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/local-config-hashes.log](../out/retest-20261123/logs/local-config-hashes.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/ls-remote-before.log](../out/retest-20261123/logs/ls-remote-before.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/ls-remote-reviews.log](../out/retest-20261123/logs/ls-remote-reviews.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/ls-remote-reviews.rc](../out/retest-20261123/logs/ls-remote-reviews.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/measure-current.json](../out/retest-20261123/logs/measure-current.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/measure-fresh.json](../out/retest-20261123/logs/measure-fresh.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/no-product-changes.log](../out/retest-20261123/logs/no-product-changes.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/normalize-fixture-time.log](../out/retest-20261123/logs/normalize-fixture-time.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/ownership.log](../out/retest-20261123/logs/ownership.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/panel-geometry.log](../out/retest-20261123/logs/panel-geometry.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/probe-hash-check.log](../out/retest-20261123/logs/probe-hash-check.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/product-diff-final.log](../out/retest-20261123/logs/product-diff-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/push-reviews.log](../out/retest-20261123/logs/push-reviews.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/push-reviews.rc](../out/retest-20261123/logs/push-reviews.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/pytest-final.log](../out/retest-20261123/logs/pytest-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/pytest-final.rc](../out/retest-20261123/logs/pytest-final.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/pytest-full.log](../out/retest-20261123/logs/pytest-full.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/pytest-full.rc](../out/retest-20261123/logs/pytest-full.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/pytest-isolated.log](../out/retest-20261123/logs/pytest-isolated.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/pytest-isolated.rc](../out/retest-20261123/logs/pytest-isolated.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/runtime-chat.json](../out/retest-20261123/logs/runtime-chat.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/runtime-chat.log](../out/retest-20261123/logs/runtime-chat.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/runtime-chat.rc](../out/retest-20261123/logs/runtime-chat.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/runtime-long-mid.json](../out/retest-20261123/logs/runtime-long-mid.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/runtime-long-mid.log](../out/retest-20261123/logs/runtime-long-mid.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/runtime-long-mid.rc](../out/retest-20261123/logs/runtime-long-mid.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/runtime-search-none.json](../out/retest-20261123/logs/runtime-search-none.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/runtime-search-none.log](../out/retest-20261123/logs/runtime-search-none.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/runtime-search-none.rc](../out/retest-20261123/logs/runtime-search-none.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/runtime-summary.log](../out/retest-20261123/logs/runtime-summary.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/runtime.log](../out/retest-20261123/logs/runtime.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/verification.log](../out/retest-20261123/logs/verification.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/logs/worktree.log](../out/retest-20261123/logs/worktree.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/long-mid.md](../out/retest-20261123/long-mid.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/measure.py](../out/retest-20261123/measure.py) | Reproduce the bounded review using fresh QML shots and tracked deva references. | 随对应职责变更维护 |
| [out/retest-20261123/qml/chat.png](../out/retest-20261123/qml/chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/qml/delete-confirm.png](../out/retest-20261123/qml/delete-confirm.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/qml/long-bottom.png](../out/retest-20261123/qml/long-bottom.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/qml/long-mid.png](../out/retest-20261123/qml/long-mid.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/qml/search-none.png](../out/retest-20261123/qml/search-none.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/qml/settings-about.png](../out/retest-20261123/qml/settings-about.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/qml/settings-extensions.png](../out/retest-20261123/qml/settings-extensions.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/qml/settings-general.png](../out/retest-20261123/qml/settings-general.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/qml/settings-models.png](../out/retest-20261123/qml/settings-models.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/review-commits.json](../out/retest-20261123/review-commits.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/runtime_probe.py](../out/retest-20261123/runtime_probe.py) | Observe the real headless capture path without modifying application state. | 随对应职责变更维护 |
| [out/retest-20261123/settings-about.md](../out/retest-20261123/settings-about.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/settings-extensions.md](../out/retest-20261123/settings-extensions.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/settings-general.md](../out/retest-20261123/settings-general.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/retest-20261123/settings-models.md](../out/retest-20261123/settings-models.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/structure-review/d3-attribution.json](../out/structure-review/d3-attribution.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/structure-review/d3-attribution.log](../out/structure-review/d3-attribution.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/structure-review/d3-attribution.rc](../out/structure-review/d3-attribution.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/structure-review/d3-panel-detail.json](../out/structure-review/d3-panel-detail.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/structure-review/d3-panel-detail.log](../out/structure-review/d3-panel-detail.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/structure-review/d3-panel-detail.rc](../out/structure-review/d3-panel-detail.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/structure-review/d3_attribution.py](../out/structure-review/d3_attribution.py) | D3: inclusive historical white bbox; same <=2/>8 buckets as modal attribution. | 随对应职责变更维护 |
| [out/structure-review/d3_panel_detail.py](../out/structure-review/d3_panel_detail.py) | 代码模块 d3_panel_detail | 随对应职责变更维护 |
| [out/structure-review/deva-picker-css.log](../out/structure-review/deva-picker-css.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/structure-review/deva-scrollbar.log](../out/structure-review/deva-scrollbar.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/structure-review/deva-titlebar.log](../out/structure-review/deva-titlebar.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/structure-review/image-consistency.log](../out/structure-review/image-consistency.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/structure-review/implementation-evidence.log](../out/structure-review/implementation-evidence.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/structure-review/page-diff.log](../out/structure-review/page-diff.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/structure-review/page-diff.rc](../out/structure-review/page-diff.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/structure-review/qml-picker-position.log](../out/structure-review/qml-picker-position.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/structure-review/qml/chat.png](../out/structure-review/qml/chat.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/structure-review/qml/model-picker.png](../out/structure-review/qml/model-picker.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/structure-review/shot-chat.log](../out/structure-review/shot-chat.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/structure-review/shot-chat.rc](../out/structure-review/shot-chat.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/structure-review/shot-picker.log](../out/structure-review/shot-picker.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/structure-review/shot-picker.rc](../out/structure-review/shot-picker.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/structure-review/source-hashes.log](../out/structure-review/source-hashes.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/structure-review/start-head.log](../out/structure-review/start-head.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/structure-review/start-remote.log](../out/structure-review/start-remote.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/structure-review/start-status.log](../out/structure-review/start-status.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/structure-review/targeted-tests.log](../out/structure-review/targeted-tests.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/structure-review/targeted-tests.rc](../out/structure-review/targeted-tests.rc) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/structure-review/verification.log](../out/structure-review/verification.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/AUDIT.md](../out/theme-settings/AUDIT.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/CONTRAST.md](../out/theme-settings/CONTRAST.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/PluginSettingsPane.before.qml](../out/theme-settings/PluginSettingsPane.before.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/README-reproduce.md](../out/theme-settings/README-reproduce.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/REPORT.md](../out/theme-settings/REPORT.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/SettingsModal.before.qml](../out/theme-settings/SettingsModal.before.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/Theme.before.qml](../out/theme-settings/Theme.before.qml) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/after.log](../out/theme-settings/after.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/after/about-dark.png](../out/theme-settings/after/about-dark.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/after/about-light.png](../out/theme-settings/after/about-light.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/after/custom-model-dark.png](../out/theme-settings/after/custom-model-dark.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/after/custom-model-light.png](../out/theme-settings/after/custom-model-light.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/after/extensions-dark.png](../out/theme-settings/after/extensions-dark.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/after/extensions-light.png](../out/theme-settings/after/extensions-light.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/after/general-dark.png](../out/theme-settings/after/general-dark.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/after/general-light.png](../out/theme-settings/after/general-light.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/after/identities-dark.png](../out/theme-settings/after/identities-dark.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/after/identities-light.png](../out/theme-settings/after/identities-light.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/after/mcp-dark.png](../out/theme-settings/after/mcp-dark.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/after/mcp-disabled-dark.png](../out/theme-settings/after/mcp-disabled-dark.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/after/mcp-disabled-light.png](../out/theme-settings/after/mcp-disabled-light.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/after/mcp-filled-dark.png](../out/theme-settings/after/mcp-filled-dark.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/after/mcp-filled-light.png](../out/theme-settings/after/mcp-filled-light.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/after/mcp-hover-dark.png](../out/theme-settings/after/mcp-hover-dark.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/after/mcp-hover-light.png](../out/theme-settings/after/mcp-hover-light.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/after/mcp-light.png](../out/theme-settings/after/mcp-light.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/after/mcp-pressed-dark.png](../out/theme-settings/after/mcp-pressed-dark.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/after/mcp-pressed-light.png](../out/theme-settings/after/mcp-pressed-light.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/after/models-advanced-dark.png](../out/theme-settings/after/models-advanced-dark.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/after/models-advanced-light.png](../out/theme-settings/after/models-advanced-light.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/after/models-dark.png](../out/theme-settings/after/models-dark.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/after/models-light.png](../out/theme-settings/after/models-light.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/after/models-provider-dark.png](../out/theme-settings/after/models-provider-dark.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/after/models-provider-light.png](../out/theme-settings/after/models-provider-light.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/after/overview-dark.png](../out/theme-settings/after/overview-dark.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/after/overview-light.png](../out/theme-settings/after/overview-light.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/after/text-regions.json](../out/theme-settings/after/text-regions.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/audit.py](../out/theme-settings/audit.py) | 代码模块 audit | 随对应职责变更维护 |
| [out/theme-settings/before.log](../out/theme-settings/before.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/before/about-dark.png](../out/theme-settings/before/about-dark.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/before/about-light.png](../out/theme-settings/before/about-light.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/before/custom-model-dark.png](../out/theme-settings/before/custom-model-dark.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/before/custom-model-light.png](../out/theme-settings/before/custom-model-light.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/before/extensions-dark.png](../out/theme-settings/before/extensions-dark.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/before/extensions-light.png](../out/theme-settings/before/extensions-light.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/before/general-dark.png](../out/theme-settings/before/general-dark.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/before/general-light.png](../out/theme-settings/before/general-light.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/before/identities-dark.png](../out/theme-settings/before/identities-dark.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/before/identities-light.png](../out/theme-settings/before/identities-light.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/before/mcp-dark.png](../out/theme-settings/before/mcp-dark.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/before/mcp-disabled-dark.png](../out/theme-settings/before/mcp-disabled-dark.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/before/mcp-disabled-light.png](../out/theme-settings/before/mcp-disabled-light.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/before/mcp-filled-dark.png](../out/theme-settings/before/mcp-filled-dark.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/before/mcp-filled-light.png](../out/theme-settings/before/mcp-filled-light.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/before/mcp-hover-dark.png](../out/theme-settings/before/mcp-hover-dark.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/before/mcp-hover-light.png](../out/theme-settings/before/mcp-hover-light.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/before/mcp-light.png](../out/theme-settings/before/mcp-light.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/before/mcp-pressed-dark.png](../out/theme-settings/before/mcp-pressed-dark.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/before/mcp-pressed-light.png](../out/theme-settings/before/mcp-pressed-light.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/before/models-advanced-dark.png](../out/theme-settings/before/models-advanced-dark.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/before/models-advanced-light.png](../out/theme-settings/before/models-advanced-light.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/before/models-dark.png](../out/theme-settings/before/models-dark.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/before/models-light.png](../out/theme-settings/before/models-light.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/before/models-provider-dark.png](../out/theme-settings/before/models-provider-dark.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/before/models-provider-light.png](../out/theme-settings/before/models-provider-light.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/before/text-regions.json](../out/theme-settings/before/text-regions.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/changes.diff](../out/theme-settings/changes.diff) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/contrast.json](../out/theme-settings/contrast.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/contrast.log](../out/theme-settings/contrast.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/contrast.py](../out/theme-settings/contrast.py) | 代码模块 contrast | 随对应职责变更维护 |
| [out/theme-settings/deva-controls.css](../out/theme-settings/deva-controls.css) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/deva-tokens.css](../out/theme-settings/deva-tokens.css) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/git-audit.log](../out/theme-settings/git-audit.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/pytest-first.exit](../out/theme-settings/pytest-first.exit) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/pytest-first.log](../out/theme-settings/pytest-first.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/pytest.exit](../out/theme-settings/pytest.exit) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/pytest.log](../out/theme-settings/pytest.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/reference-hashes.txt](../out/theme-settings/reference-hashes.txt) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/render.py](../out/theme-settings/render.py) | 代码模块 render | 随对应职责变更维护 |
| [out/theme-settings/report.py](../out/theme-settings/report.py) | 代码模块 report | 随对应职责变更维护 |
| [out/theme-settings/run_tests.py](../out/theme-settings/run_tests.py) | 代码模块 run_tests | 随对应职责变更维护 |
| [out/theme-settings/targeted.log](../out/theme-settings/targeted.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/theme-settings/user.png](../out/theme-settings/user.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/workspace-mount/REPORT.md](../out/workspace-mount/REPORT.md) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/workspace-mount/after.log](../out/workspace-mount/after.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/workspace-mount/after.png](../out/workspace-mount/after.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/workspace-mount/baseline-ui.log](../out/workspace-mount/baseline-ui.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/workspace-mount/before.log](../out/workspace-mount/before.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/workspace-mount/before.png](../out/workspace-mount/before.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/workspace-mount/dialog-mouse.log](../out/workspace-mount/dialog-mouse.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/workspace-mount/dialog-selection.png](../out/workspace-mount/dialog-selection.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/workspace-mount/dialog-tree.log](../out/workspace-mount/dialog-tree.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/workspace-mount/dialog.png](../out/workspace-mount/dialog.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/workspace-mount/dialog_mouse.py](../out/workspace-mount/dialog_mouse.py) | 代码模块 dialog_mouse | 随对应职责变更维护 |
| [out/workspace-mount/failure-targeted.log](../out/workspace-mount/failure-targeted.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/workspace-mount/fix.diff](../out/workspace-mount/fix.diff) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/workspace-mount/git-start.log](../out/workspace-mount/git-start.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/workspace-mount/inspection.log](../out/workspace-mount/inspection.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/workspace-mount/layer-targeted.log](../out/workspace-mount/layer-targeted.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/workspace-mount/mouse.log](../out/workspace-mount/mouse.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/workspace-mount/pixels.log](../out/workspace-mount/pixels.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/workspace-mount/pytest-final.exit](../out/workspace-mount/pytest-final.exit) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/workspace-mount/pytest-final.log](../out/workspace-mount/pytest-final.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/workspace-mount/pytest-full.log](../out/workspace-mount/pytest-full.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/workspace-mount/regression-before.log](../out/workspace-mount/regression-before.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/workspace-mount/repro_mount.py](../out/workspace-mount/repro_mount.py) | 代码模块 repro_mount | 随对应职责变更维护 |
| [out/workspace-mount/run_full.py](../out/workspace-mount/run_full.py) | 代码模块 run_full | 随对应职责变更维护 |
| [out/workspace-mount/screenshots.json](../out/workspace-mount/screenshots.json) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/workspace-mount/targeted.log](../out/workspace-mount/targeted.log) | 项目资源或说明文件 | 随对应职责变更维护 |
| [out/workspace-mount/user.png](../out/workspace-mount/user.png) | 项目资源或说明文件 | 随对应职责变更维护 |
| [scripts/deva_qt_smoke.py](../scripts/deva_qt_smoke.py) | 真实 Qt（offscreen）界面冒烟：输入 → 点发送 → 绑定刷新。 | 随对应职责变更维护 |
| [scripts/deva_slice.py](../scripts/deva_slice.py) | 纵向切片真机脚本：发送一条消息 → 假 provider 回复 → 工具允许/拒绝 → 落盘 → 重启读回。 | 随对应职责变更维护 |
| [scripts/deva_ui_shots.py](../scripts/deva_ui_shots.py) | 真实 Qt（offscreen）主窗口截图：会话列表 / 聊天 / 工具卡与图片 / 待办胶囊 / 设置页。 | 随对应职责变更维护 |
| [scripts/parity/blur_backend_probe.py](../scripts/parity/blur_backend_probe.py) | Compare production shadow with a CSS-style conversion only in a copied probe. | 随对应职责变更维护 |
| [scripts/parity/bot_detail_ui.py](../scripts/parity/bot_detail_ui.py) | Actual QML config-management roundtrip. Does not claim external bot connectivity. | 随对应职责变更维护 |
| [scripts/parity/boundary_phase_matrix.py](../scripts/parity/boundary_phase_matrix.py) | Probe-only phase/shape/size/blur matrix; no production token changes. | 随对应职责变更维护 |
| [scripts/parity/build_humation.mjs](../scripts/parity/build_humation.mjs) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/build_qt611_fcitx.sh](../scripts/parity/build_qt611_fcitx.sh) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/c9_compare.py](../scripts/parity/c9_compare.py) | C9：原版 Electron safeStorage 成功态 vs 移植版同状态，同尺寸并排对照。 | 随对应职责变更维护 |
| [scripts/parity/closeout/identical_os.py](../scripts/parity/closeout/identical_os.py) | Launch isolated real D-Bus + GNOME Secret Service; no mocked credential API. | 随对应职责变更维护 |
| [scripts/parity/closeout/measure_phases.py](../scripts/parity/closeout/measure_phases.py) | 代码模块 measure_phases | 随对应职责变更维护 |
| [scripts/parity/closeout/phase-capture.py](../scripts/parity/closeout/phase-capture.py) | 代码模块 phase-capture | 随对应职责变更维护 |
| [scripts/parity/closeout/phase-reference.py](../scripts/parity/closeout/phase-reference.py) | 代码模块 phase-reference | 随对应职责变更维护 |
| [scripts/parity/closeout/phase-session.py](../scripts/parity/closeout/phase-session.py) | Launch isolated real D-Bus + GNOME Secret Service; no mocked credential API. | 随对应职责变更维护 |
| [scripts/parity/closeout/qt_os.py](../scripts/parity/closeout/qt_os.py) | 代码模块 qt_os | 随对应职责变更维护 |
| [scripts/parity/closeout/saved_ui.mjs](../scripts/parity/closeout/saved_ui.mjs) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/compare.sh](../scripts/parity/compare.sh) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/compare_frameless_shots.py](../scripts/parity/compare_frameless_shots.py) | Compare before/after RGB pixels and each image against the retained deva reference. | 随对应职责变更维护 |
| [scripts/parity/decision_manual_ui.py](../scripts/parity/decision_manual_ui.py) | 代码模块 decision_manual_ui | 随对应职责变更维护 |
| [scripts/parity/decision_ui.py](../scripts/parity/decision_ui.py) | 代码模块 decision_ui | 随对应职责变更维护 |
| [scripts/parity/deep_composite_probe.py](../scripts/parity/deep_composite_probe.py) | Isolate QColor/CSS parsing and default/explicit source-over; no production edits. | 随对应职责变更维护 |
| [scripts/parity/deep_pixel_measure.py](../scripts/parity/deep_pixel_measure.py) | Compare isolated renderer perturbations; reference is the preserved prior run. | 随对应职责变更维护 |
| [scripts/parity/deep_pixel_probe.py](../scripts/parity/deep_pixel_probe.py) | 代码模块 deep_pixel_probe | 随对应职责变更维护 |
| [scripts/parity/deep_shadow_color_probe.py](../scripts/parity/deep_shadow_color_probe.py) | Compare production shadow with a CSS-style conversion only in a copied probe. | 随对应职责变更维护 |
| [scripts/parity/deva_dom.mjs](../scripts/parity/deva_dom.mjs) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/deva_original_shots.sh](../scripts/parity/deva_original_shots.sh) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/deva_page_shot.sh](../scripts/parity/deva_page_shot.sh) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/deva_pages_all.sh](../scripts/parity/deva_pages_all.sh) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/draft_evidence.py](../scripts/parity/draft_evidence.py) | 代码模块 draft_evidence | 随对应职责变更维护 |
| [scripts/parity/electron_safe_storage_session.py](../scripts/parity/electron_safe_storage_session.py) | C9：把原版 Electron 的 safeStorage 接到私有 D-Bus/GNOME Secret Service 上跑一次真实验证。 | 随对应职责变更维护 |
| [scripts/parity/electron_x_disconnect_probe.cjs](../scripts/parity/electron_x_disconnect_probe.cjs) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/electron_x_disconnect_probe.py](../scripts/parity/electron_x_disconnect_probe.py) | Minimal real Electron/Xvfb shutdown callback reproduction. No deva startup. | 随对应职责变更维护 |
| [scripts/parity/environment_chooser_probe.cjs](../scripts/parity/environment_chooser_probe.cjs) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/environment_ime_probe.py](../scripts/parity/environment_ime_probe.py) | 代码模块 environment_ime_probe | 随对应职责变更维护 |
| [scripts/parity/extensions_calibration_evidence.py](../scripts/parity/extensions_calibration_evidence.py) | 代码模块 extensions_calibration_evidence | 随对应职责变更维护 |
| [scripts/parity/extensions_exact_evidence.py](../scripts/parity/extensions_exact_evidence.py) | 代码模块 extensions_exact_evidence | 随对应职责变更维护 |
| [scripts/parity/extensions_final_evidence.py](../scripts/parity/extensions_final_evidence.py) | 代码模块 extensions_final_evidence | 随对应职责变更维护 |
| [scripts/parity/extensions_finish_evidence.py](../scripts/parity/extensions_finish_evidence.py) | 代码模块 extensions_finish_evidence | 随对应职责变更维护 |
| [scripts/parity/extensions_finish_reference.py](../scripts/parity/extensions_finish_reference.py) | 代码模块 extensions_finish_reference | 随对应职责变更维护 |
| [scripts/parity/extensions_os_evidence.py](../scripts/parity/extensions_os_evidence.py) | 代码模块 extensions_os_evidence | 随对应职责变更维护 |
| [scripts/parity/extensions_os_session.py](../scripts/parity/extensions_os_session.py) | Launch isolated real D-Bus + GNOME Secret Service; no mocked credential API. | 随对应职责变更维护 |
| [scripts/parity/extensions_reference_cdp.mjs](../scripts/parity/extensions_reference_cdp.mjs) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/extensions_roles_evidence.py](../scripts/parity/extensions_roles_evidence.py) | 代码模块 extensions_roles_evidence | 随对应职责变更维护 |
| [scripts/parity/extensions_runtime_evidence.py](../scripts/parity/extensions_runtime_evidence.py) | 代码模块 extensions_runtime_evidence | 随对应职责变更维护 |
| [scripts/parity/extensions_secret_double.py](../scripts/parity/extensions_secret_double.py) | 代码模块 extensions_secret_double | 随对应职责变更维护 |
| [scripts/parity/extensions_shell_evidence.py](../scripts/parity/extensions_shell_evidence.py) | 代码模块 extensions_shell_evidence | 随对应职责变更维护 |
| [scripts/parity/extensions_typeahead_evidence.py](../scripts/parity/extensions_typeahead_evidence.py) | 代码模块 extensions_typeahead_evidence | 随对应职责变更维护 |
| [scripts/parity/feature_parity_evidence.py](../scripts/parity/feature_parity_evidence.py) | 功能补齐的真机证据：真实 QML 窗口 + 真实鼠标/键盘事件 + grabWindow 截图。 | 随对应职责变更维护 |
| [scripts/parity/feature_review/circle-reference.py](../scripts/parity/feature_review/circle-reference.py) | 代码模块 circle-reference | 随对应职责变更维护 |
| [scripts/parity/feature_review/circle-run.py](../scripts/parity/feature_review/circle-run.py) | 代码模块 circle-run | 随对应职责变更维护 |
| [scripts/parity/feature_review/electron_os.py](../scripts/parity/feature_review/electron_os.py) | Launch isolated real D-Bus + GNOME Secret Service; no mocked credential API. | 随对应职责变更维护 |
| [scripts/parity/feature_review/filter_evidence.py](../scripts/parity/feature_review/filter_evidence.py) | 代码模块 filter_evidence | 随对应职责变更维护 |
| [scripts/parity/feature_review/flat-reference.py](../scripts/parity/feature_review/flat-reference.py) | 代码模块 flat-reference | 随对应职责变更维护 |
| [scripts/parity/feature_review/flat.py](../scripts/parity/feature_review/flat.py) | 代码模块 flat | 随对应职责变更维护 |
| [scripts/parity/feature_review/provider_probe.py](../scripts/parity/feature_review/provider_probe.py) | 代码模块 provider_probe | 随对应职责变更维护 |
| [scripts/parity/feature_review/proxy_evidence.py](../scripts/parity/feature_review/proxy_evidence.py) | Real loopback HTTP requests proving env-proxy and direct routes (no system proxy claim). | 随对应职责变更维护 |
| [scripts/parity/feature_review/qt_os.py](../scripts/parity/feature_review/qt_os.py) | 代码模块 qt_os | 随对应职责变更维护 |
| [scripts/parity/feature_review/roster_evidence.py](../scripts/parity/feature_review/roster_evidence.py) | 代码模块 roster_evidence | 随对应职责变更维护 |
| [scripts/parity/feature_review/rounding_session.py](../scripts/parity/feature_review/rounding_session.py) | Launch isolated real D-Bus + GNOME Secret Service; no mocked credential API. | 随对应职责变更维护 |
| [scripts/parity/feature_review/saved_ui.mjs](../scripts/parity/feature_review/saved_ui.mjs) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/feishu_config_ui.py](../scripts/parity/feishu_config_ui.py) | 代码模块 feishu_config_ui | 随对应职责变更维护 |
| [scripts/parity/fetch_secret_service.py](../scripts/parity/fetch_secret_service.py) | 代码模块 fetch_secret_service | 随对应职责变更维护 |
| [scripts/parity/final_port/bots_ui.py](../scripts/parity/final_port/bots_ui.py) | Actual QML config-management roundtrip. Does not claim external bot connectivity. | 随对应职责变更维护 |
| [scripts/parity/final_port/build_audit.py](../scripts/parity/final_port/build_audit.py) | 代码模块 build_audit | 随对应职责变更维护 |
| [scripts/parity/final_port/compact_ui.py](../scripts/parity/final_port/compact_ui.py) | 代码模块 compact_ui | 随对应职责变更维护 |
| [scripts/parity/final_port/compare_identical.py](../scripts/parity/final_port/compare_identical.py) | 同数据 fixture：原版 Electron 与 Qt 的 MCP 详情并排对照 + 字段纵向坐标核对。 | 随对应职责变更维护 |
| [scripts/parity/final_port/cron_timer.py](../scripts/parity/final_port/cron_timer.py) | Wait for a real UTC cron minute; no clock monkeypatch. | 随对应职责变更维护 |
| [scripts/parity/final_port/feature-map.json](../scripts/parity/final_port/feature-map.json) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/final_port/identical_os.py](../scripts/parity/final_port/identical_os.py) | Launch isolated real D-Bus + GNOME Secret Service; no mocked credential API. | 随对应职责变更维护 |
| [scripts/parity/final_port/inventory.py](../scripts/parity/final_port/inventory.py) | Reproducible source inventory: all IPC registrations, bridge calls, UI hooks. | 随对应职责变更维护 |
| [scripts/parity/final_port/mentions_ui.py](../scripts/parity/final_port/mentions_ui.py) | 代码模块 mentions_ui | 随对应职责变更维护 |
| [scripts/parity/final_port/menu_edges.py](../scripts/parity/final_port/menu_edges.py) | 代码模块 menu_edges | 随对应职责变更维护 |
| [scripts/parity/final_port/proxy_routes.py](../scripts/parity/final_port/proxy_routes.py) | Real sockets + real libproxy/WebKit PAC; never substitutes a proxy resolver. | 随对应职责变更维护 |
| [scripts/parity/final_port/qt_os.py](../scripts/parity/final_port/qt_os.py) | 代码模块 qt_os | 随对应职责变更维护 |
| [scripts/parity/final_port/saved_ui.mjs](../scripts/parity/final_port/saved_ui.mjs) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/final_port/tasks_ui.py](../scripts/parity/final_port/tasks_ui.py) | 代码模块 tasks_ui | 随对应职责变更维护 |
| [scripts/parity/final_port/unread_attention.py](../scripts/parity/final_port/unread_attention.py) | 代码模块 unread_attention | 随对应职责变更维护 |
| [scripts/parity/final_port/validation_index.py](../scripts/parity/final_port/validation_index.py) | 代码模块 validation_index | 随对应职责变更维护 |
| [scripts/parity/font_backend_probe.py](../scripts/parity/font_backend_probe.py) | 代码模块 font_backend_probe | 随对应职责变更维护 |
| [scripts/parity/full_app_ime.py](../scripts/parity/full_app_ime.py) | Instrument the production entry point; real fcitx keyboard, no fake host/model. | 随对应职责变更维护 |
| [scripts/parity/full_app_ime_run.sh](../scripts/parity/full_app_ime_run.sh) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/full_app_ime_session.sh](../scripts/parity/full_app_ime_session.sh) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/full_app_local_turn.py](../scripts/parity/full_app_local_turn.py) | Instrument the production entry point; real fcitx keyboard, no fake host/model. | 随对应职责变更维护 |
| [scripts/parity/gen_avatars.mjs](../scripts/parity/gen_avatars.mjs) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/gen_icons.mjs](../scripts/parity/gen_icons.mjs) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/git_display/advanced_interaction.py](../scripts/parity/git_display/advanced_interaction.py) | 代码模块 advanced_interaction | 随对应职责变更维护 |
| [scripts/parity/git_display/branch_pixels.py](../scripts/parity/git_display/branch_pixels.py) | Sample the unscaled QML branch-menu screenshots at fixed coordinates. | 随对应职责变更维护 |
| [scripts/parity/git_display/branches_interaction.py](../scripts/parity/git_display/branches_interaction.py) | 代码模块 branches_interaction | 随对应职责变更维护 |
| [scripts/parity/git_display/interaction.py](../scripts/parity/git_display/interaction.py) | 代码模块 interaction | 随对应职责变更维护 |
| [scripts/parity/git_display/menu_interaction.py](../scripts/parity/git_display/menu_interaction.py) | 代码模块 menu_interaction | 随对应职责变更维护 |
| [scripts/parity/git_display/menu_pixels.py](../scripts/parity/git_display/menu_pixels.py) | 代码模块 menu_pixels | 随对应职责变更维护 |
| [scripts/parity/git_display/page_pixels.py](../scripts/parity/git_display/page_pixels.py) | Actual screenshot samples; no image scaling, compositing or color replacement. | 随对应职责变更维护 |
| [scripts/parity/git_display/pixels.py](../scripts/parity/git_display/pixels.py) | 代码模块 pixels | 随对应职责变更维护 |
| [scripts/parity/git_display/reference.cjs](../scripts/parity/git_display/reference.cjs) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/git_display/reference.py](../scripts/parity/git_display/reference.py) | 代码模块 reference | 随对应职责变更维护 |
| [scripts/parity/local_model_fixture.py](../scripts/parity/local_model_fixture.py) | Loopback OpenAI SSE fixture. This is not an external model. | 随对应职责变更维护 |
| [scripts/parity/local_turn_run.sh](../scripts/parity/local_turn_run.sh) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/local_turn_session.sh](../scripts/parity/local_turn_session.sh) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/make_chat_fixture.py](../scripts/parity/make_chat_fixture.py) | 生成对话页截图用的固定会话数据（只写目标目录，供两边共用同一个 DEVA_HOME 数据）。 | 随对应职责变更维护 |
| [scripts/parity/make_pages_config.py](../scripts/parity/make_pages_config.py) | 给逐页对比补一份可复现的 config.json（语言 / 主题 / 一个可用模型）。 | 随对应职责变更维护 |
| [scripts/parity/make_pages_fixture.py](../scripts/parity/make_pages_fixture.py) | 生成本轮逐页对比用的固定数据（只写目标目录，原版与 QML 两侧共用同一 DEVA_HOME）。 | 随对应职责变更维护 |
| [scripts/parity/make_qml_home.py](../scripts/parity/make_qml_home.py) | 从原版那份固定数据生成 QML 壳的数据目录（同一份 chats + 同一份 config）。 | 随对应职责变更维护 |
| [scripts/parity/measure_diff.py](../scripts/parity/measure_diff.py) | 逐页量化两版截图的差异，输出可直接抄进台账的表。 | 随对应职责变更维护 |
| [scripts/parity/measure_extensions_calibration.py](../scripts/parity/measure_extensions_calibration.py) | Measure actual screenshot ink and saved DOM/QML geometry; Pillow only in this audit. | 随对应职责变更维护 |
| [scripts/parity/measure_extensions_final.py](../scripts/parity/measure_extensions_final.py) | Compare opened menus against saved original-renderer evidence. | 随对应职责变更维护 |
| [scripts/parity/member_creation_rules.py](../scripts/parity/member_creation_rules.py) | 代码模块 member_creation_rules | 随对应职责变更维护 |
| [scripts/parity/member_creation_ui.py](../scripts/parity/member_creation_ui.py) | 代码模块 member_creation_ui | 随对应职责变更维护 |
| [scripts/parity/member_dispatch_ui.py](../scripts/parity/member_dispatch_ui.py) | 代码模块 member_dispatch_ui | 随对应职责变更维护 |
| [scripts/parity/member_folder_ui.py](../scripts/parity/member_folder_ui.py) | 代码模块 member_folder_ui | 随对应职责变更维护 |
| [scripts/parity/member_tools_ui.py](../scripts/parity/member_tools_ui.py) | Actual QML events -> model protocol fixture -> production tool runtime and persisted stores. | 随对应职责变更维护 |
| [scripts/parity/missing_model_evidence.py](../scripts/parity/missing_model_evidence.py) | No credentials: exercise the real host's provider resolution without a fake model. | 随对应职责变更维护 |
| [scripts/parity/native_screen_probe.py](../scripts/parity/native_screen_probe.py) | 代码模块 native_screen_probe | 随对应职责变更维护 |
| [scripts/parity/nonmac_branch.py](../scripts/parity/nonmac_branch.py) | 代码模块 nonmac_branch | 随对应职责变更维护 |
| [scripts/parity/order_prefix_bisect.py](../scripts/parity/order_prefix_bisect.py) | Bounded first-level prefix split. Never interprets a passing half as root cause. | 随对应职责变更维护 |
| [scripts/parity/page_diff.py](../scripts/parity/page_diff.py) | 逐页量化：原版截图 vs QML 截图，给出可复现的差异数值 + 差异图。 | 随对应职责变更维护 |
| [scripts/parity/page_diff18.py](../scripts/parity/page_diff18.py) | 18 页逐页对照：md5 / 字节 / 像素差异百分比（原版基线 vs QML 移植版）。 | 随对应职责变更维护 |
| [scripts/parity/page_diff_table.sh](../scripts/parity/page_diff_table.sh) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/parity_all.sh](../scripts/parity/parity_all.sh) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/parity_run.sh](../scripts/parity/parity_run.sh) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/phone_browser_evidence.cjs](../scripts/parity/phone_browser_evidence.cjs) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/phone_evidence_audit.py](../scripts/parity/phone_evidence_audit.py) | 代码模块 phone_evidence_audit | 随对应职责变更维护 |
| [scripts/parity/phone_extended_browser.cjs](../scripts/parity/phone_extended_browser.cjs) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/phone_extended_evidence.py](../scripts/parity/phone_extended_evidence.py) | QML clicks -> browser input -> real encrypted WS -> ChatHost -> loopback model -> disk. | 随对应职责变更维护 |
| [scripts/parity/phone_relay_fixture.cjs](../scripts/parity/phone_relay_fixture.cjs) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/phone_roundtrip_evidence.py](../scripts/parity/phone_roundtrip_evidence.py) | QML clicks -> browser input -> real encrypted WS -> ChatHost -> loopback model -> disk. | 随对应职责变更维护 |
| [scripts/parity/phone_upload_browser.cjs](../scripts/parity/phone_upload_browser.cjs) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/phone_upload_evidence.py](../scripts/parity/phone_upload_evidence.py) | QML clicks -> browser input -> real encrypted WS -> ChatHost -> loopback model -> disk. | 随对应职责变更维护 |
| [scripts/parity/pngread.py](../scripts/parity/pngread.py) | 纯标准库 PNG 解码（8 位真彩 / 灰度 / 带 alpha，逐行反滤波）。 | 随对应职责变更维护 |
| [scripts/parity/qml_page_shot.sh](../scripts/parity/qml_page_shot.sh) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/qml_pages_all.sh](../scripts/parity/qml_pages_all.sh) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/qml_quickstart_click.py](../scripts/parity/qml_quickstart_click.py) | 空态快速开启的「真点击」验证（offscreen 真 QML 引擎 + 真鼠标事件）。 | 随对应职责变更维护 |
| [scripts/parity/qml_real_ime_probe.py](../scripts/parity/qml_real_ime_probe.py) | Real fcitx input on production Main.qml using isolated system Qt 6.8.2. | 随对应职责变更维护 |
| [scripts/parity/qt611_input_run.sh](../scripts/parity/qt611_input_run.sh) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/qt611_input_session.sh](../scripts/parity/qt611_input_session.sh) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/real_ime_session.sh](../scripts/parity/real_ime_session.sh) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/rebuild_parity.sh](../scripts/parity/rebuild_parity.sh) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/remote_scan_evidence.py](../scripts/parity/remote_scan_evidence.py) | Real QML mouse events + local RFC8628 endpoint; not Feishu tenant success. | 随对应职责变更维护 |
| [scripts/parity/rewind_interaction.py](../scripts/parity/rewind_interaction.py) | 代码模块 rewind_interaction | 随对应职责变更维护 |
| [scripts/parity/rewind_retention_ui.py](../scripts/parity/rewind_retention_ui.py) | 代码模块 rewind_retention_ui | 随对应职责变更维护 |
| [scripts/parity/rounding/capture.py](../scripts/parity/rounding/capture.py) | 代码模块 capture | 随对应职责变更维护 |
| [scripts/parity/rounding/circle-reference.py](../scripts/parity/rounding/circle-reference.py) | 代码模块 circle-reference | 随对应职责变更维护 |
| [scripts/parity/rounding/circle-run.py](../scripts/parity/rounding/circle-run.py) | 代码模块 circle-run | 随对应职责变更维护 |
| [scripts/parity/rounding/circle.py](../scripts/parity/rounding/circle.py) | 代码模块 circle | 随对应职责变更维护 |
| [scripts/parity/rounding/flat-reference.py](../scripts/parity/rounding/flat-reference.py) | 代码模块 flat-reference | 随对应职责变更维护 |
| [scripts/parity/rounding/flat.py](../scripts/parity/rounding/flat.py) | 代码模块 flat | 随对应职责变更维护 |
| [scripts/parity/rounding/measure.py](../scripts/parity/rounding/measure.py) | 代码模块 measure | 随对应职责变更维护 |
| [scripts/parity/rounding/phase_sweep.py](../scripts/parity/rounding/phase_sweep.py) | C10 续做：同一生产 TextEdit 在更细亚像素相位下的墨迹起点。 | 随对应职责变更维护 |
| [scripts/parity/rounding/reference.py](../scripts/parity/rounding/reference.py) | 代码模块 reference | 随对应职责变更维护 |
| [scripts/parity/rounding/shape_sweep.py](../scripts/parity/rounding/shape_sweep.py) | C10 续做：同一 rgba token 在不同图元尺寸/相位下的中心像素矩阵。 | 随对应职责变更维护 |
| [scripts/parity/startup_gc_evidence.py](../scripts/parity/startup_gc_evidence.py) | 代码模块 startup_gc_evidence | 随对应职责变更维护 |
| [scripts/parity/task_fallback_ui.py](../scripts/parity/task_fallback_ui.py) | Actual QML events -> model protocol fixture -> production tool runtime and persisted stores. | 随对应职责变更维护 |
| [scripts/parity/task_handoff_ui.py](../scripts/parity/task_handoff_ui.py) | 代码模块 task_handoff_ui | 随对应职责变更维护 |
| [scripts/parity/tray_success.py](../scripts/parity/tray_success.py) | F02/F03: real XEmbed system tray host on X11 (Xvfb) + QSystemTrayIcon. | 随对应职责变更维护 |
| [scripts/parity/verify_frameless_wm.py](../scripts/parity/verify_frameless_wm.py) | Exercise an already running QML window through X11 input; requires xdotool/xprop. | 随对应职责变更维护 |
| [scripts/parity/verify_menu_geometry.mjs](../scripts/parity/verify_menu_geometry.mjs) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/wayland_nested_session.sh](../scripts/parity/wayland_nested_session.sh) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/wayland_render_probe.py](../scripts/parity/wayland_render_probe.py) | 代码模块 wayland_render_probe | 随对应职责变更维护 |
| [scripts/parity/wayland_turn_probe.py](../scripts/parity/wayland_turn_probe.py) | Instrument the production entry point; real fcitx keyboard, no fake host/model. | 随对应职责变更维护 |
| [scripts/parity/web_browser_check.cjs](../scripts/parity/web_browser_check.cjs) | 自动化与验证脚本 | 随对应职责变更维护 |
| [scripts/parity/web_browser_host.py](../scripts/parity/web_browser_host.py) | 代码模块 web_browser_host | 随对应职责变更维护 |
| [scripts/parity/web_pair_ui.py](../scripts/parity/web_pair_ui.py) | 代码模块 web_pair_ui | 随对应职责变更维护 |
| [scripts/parity/webpush_payload_evidence.py](../scripts/parity/webpush_payload_evidence.py) | 代码模块 webpush_payload_evidence | 随对应职责变更维护 |
| [scripts/qml_body_probe.py](../scripts/qml_body_probe.py) | 正文层（QTextDocument + QML TextEdit）功能实测：真操作、真取值，不只看样式。 | 随对应职责变更维护 |
| [tools/audit_i18n.py](../tools/audit_i18n.py) | Reproducible catalogue/key audit; Python literals are candidates, not UI counts. | 随对应职责变更维护 |
| [tools/ci_tail.py](../tools/ci_tail.py) | Turn the tail of a CI log into check-run annotations that survive GitHub's cap. | 随对应职责变更维护 |

| [tests/tools/test_cli_lock_help.py](../tests/tools/test_cli_lock_help.py) | 验证构建占锁时帮助查询仍可用。 | 文件内说明 |

## 应用层解耦与发行验证补充

- [tests/app/test_audit_regressions_app.py](../tests/app/test_audit_regressions_app.py)：应用层解耦的维护说明、边界验证或可追溯证据。
- [tests/app/test_optimization_fixes_app.py](../tests/app/test_optimization_fixes_app.py)：应用层解耦的维护说明、边界验证或可追溯证据。
- [tests/tools/test_app_contract.py](../tests/tools/test_app_contract.py)：应用层解耦的维护说明、边界验证或可追溯证据。
- [tools/ci_release.py](../tools/ci_release.py)：验证真实发行包摘要与解包启动。

- [docs/TEST_LAYOUT.md](../docs/TEST_LAYOUT.md)：根 tests 分类布局、防遗漏门禁与 CI 职责。

- [tools/check_app_tests.py](../tools/check_app_tests.py)：CI 复制 app 与 tests/app 的独立运行门禁，拒绝旧布局、基座依赖和缺基座跳过。

- [tests/conftest.py](../tests/conftest.py)：固定共享 ROOT、tools 与 app/src 导入路径，不导入 builder。
- [tests/integration/test_test_layout.py](../tests/integration/test_test_layout.py)：磁盘测试模块归属、真实收集集合与重复节点门禁。
- [tests/tools/builder/test_launcher_contract.py](../tests/tools/builder/test_launcher_contract.py)：无需编译器的 CMake、编译定义与嵌入入口/smoke 生成契约。

| [tools/ci_gui_dependencies.py](../tools/ci_gui_dependencies.py) | 使用目标解释器验证裁剪后 Qt/qasync 事件循环、pyserial 回环及 BLE 导入；不代替硬件实测。 | 文件内中文说明 |

| [conftest.py](../conftest.py) | 全仓项目文件测试收集，不设置测试目录白名单。 |

- [tools/builder/diagnostics.py](../tools/builder/diagnostics.py)：诊断 URL 与命令凭据脱敏。
- [tests/tools/test_diagnostics.py](../tests/tools/test_diagnostics.py)：无网络重试及脱敏回归。
- [tests/tools/test_input_lock_toolchain.py](../tests/tools/test_input_lock_toolchain.py)：输入漂移、工作区互斥、占用等待与离线工具链回归。
- [docs/benchmarks/startup.py](../docs/benchmarks/startup.py)：无 root 原生产物总时长与源码分阶段启动基线。
- [app/src/utils/diagnostics.py](../app/src/utils/diagnostics.py)：诊断或隔离回归测试与共享准备。
- [tests/app/test_app_diagnostics.py](../tests/app/test_app_diagnostics.py)：诊断或隔离回归测试与共享准备。
- [tests/tools/test_toolchain_branches.py](../tests/tools/test_toolchain_branches.py)：诊断或隔离回归测试与共享准备。
- [tests/tools/test_entrypoints.py](../tests/tools/test_entrypoints.py)：诊断或隔离回归测试与共享准备。
- [tests/tools/build_fixtures.py](../tests/tools/build_fixtures.py)：诊断或隔离回归测试与共享准备。
