"""数据根目录与旧名兼容：改名不能丢用户配置，也不能让旧配置静默失效。

覆盖两件事：
- `utils.app_home.app_home()` 的判定顺序（新变量 > 旧变量 > 新目录 > 旧目录）；
- 打包工具与 `utils.paths` 对旧 `[tool.py_upper]` 段 / 旧环境变量的兼容读取。
"""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest

# 宿主固定的工作区根：工程目录已改名为 ai_upper，但宿主的 workspaceRoot 仍写死这条
# 旧路径，磁盘上以软链 `py_upper -> ai_upper` 兼容；历史报告里也留着这条前缀。
# 常量保持旧值，下面按它把历史文本规范化掉。
# 文档里写死它是「记录真实路径」，不是残留旧名——CI 的检出根在别处，
# 所以这里必须是常量，不能靠 `str(root)` 推导。
HOST_FIXED_WORKSPACE = "/home/agent/shared_workspace/py_upper"


def _isolate_home(monkeypatch, tmp_path):
    """把 `Path.home()` 指到临时目录，避免读到真机上的 `~/.ai_upper` / `~/.deva`。"""
    home = tmp_path / "user"
    home.mkdir()
    monkeypatch.setattr(Path, "home", classmethod(lambda cls: home))
    monkeypatch.delenv("AI_UPPER_HOME", raising=False)
    monkeypatch.delenv("DEVA_HOME", raising=False)
    return home


def test_app_home_prefers_the_new_directory(tmp_path, monkeypatch):
    home = _isolate_home(monkeypatch, tmp_path)
    (home / ".deva").mkdir()
    (home / ".ai_upper").mkdir()

    from utils.app_home import app_home

    assert app_home() == home / ".ai_upper"


def test_app_home_keeps_using_the_legacy_directory(tmp_path, monkeypatch):
    home = _isolate_home(monkeypatch, tmp_path)
    (home / ".deva").mkdir()

    from utils.app_home import app_home

    assert app_home() == home / ".deva"


def test_app_home_defaults_to_the_new_name_on_a_fresh_machine(tmp_path, monkeypatch):
    home = _isolate_home(monkeypatch, tmp_path)

    from utils.app_home import app_home

    assert app_home() == home / ".ai_upper"


def test_app_home_prefers_the_new_variable_over_the_legacy_one(tmp_path, monkeypatch):
    _isolate_home(monkeypatch, tmp_path)
    monkeypatch.setenv("DEVA_HOME", str(tmp_path / "legacy"))
    monkeypatch.setenv("AI_UPPER_HOME", str(tmp_path / "current"))

    from utils.app_home import app_home

    assert app_home() == tmp_path / "current"


def test_app_home_still_honours_deva_home(tmp_path, monkeypatch):
    _isolate_home(monkeypatch, tmp_path)
    monkeypatch.setenv("DEVA_HOME", str(tmp_path / "legacy"))

    from utils.app_home import app_home

    assert app_home() == tmp_path / "legacy"


def test_services_and_entries_share_one_data_home(tmp_path, monkeypatch):
    """五个服务原先各读一遍 `DEVA_HOME`；目录判定现在只有一份实现。"""
    _isolate_home(monkeypatch, tmp_path)
    (tmp_path / "user" / ".deva").mkdir()

    from mvvm.services.chat_session_store import ChatSessionStore
    from mvvm.services.persona_store import PersonaStore
    from mvvm.services.secrets_vault import SecretsVault
    from mvvm.services.settings_service import default_home

    expected = tmp_path / "user" / ".deva"
    assert default_home() == expected
    assert ChatSessionStore().home == expected
    assert PersonaStore().home == expected
    assert SecretsVault()._home == expected  # 密钥库不对外暴露 home，直接看落点


def test_packager_reads_the_builder_configuration_section(monkeypatch):
    """改名前的 `[tool.py_upper]` 工作副本还能直接构建。"""
    import builder.config as config

    monkeypatch.setattr(config, "load_app_config", lambda: {
        "project": {"version": "0.17.33"},
        "tool": {"builder": {"app": {"name": "Legacy App", "identifier": "com.example.legacy"}}},
    })
    assert config.app_name() == "Legacy App"
    assert config.app_identifier() == "com.example.legacy"


def test_the_current_section_wins_over_the_legacy_one(monkeypatch):
    import builder.config as config

    monkeypatch.setattr(config, "load_app_config", lambda: {
        "project": {"version": "0.17.33"},
        "tool": {
            "py_upper": {"app": {"name": "Legacy App"}},
            "builder": {"app": {"name": "Current App"}},
        },
    })
    assert config.app_name() == "Current App"


def test_packager_uses_the_product_name(tmp_path, monkeypatch):
    import builder.config as config

    monkeypatch.setattr(config, "load_app_config", lambda: {"project": {"version": "0.17.33"}, "tool": {"builder": {"app": {"name": "ai_upper"}}}})
    assert config.app_name() == "ai_upper"


def test_paths_reads_the_launcher_name_variable(monkeypatch):
    from utils import paths

    monkeypatch.delenv(paths.APP_NAME_ENV, raising=False)
    monkeypatch.setenv("BUILDER_APP_NAME", "Legacy Name")
    assert paths.app_name() == "Legacy Name"


def test_paths_reads_the_launcher_bundle_home(monkeypatch, tmp_path):
    from utils import paths

    monkeypatch.delenv(paths.BUNDLE_HOME_ENV, raising=False)
    monkeypatch.setenv("BUILDER_HOME", str(tmp_path))
    assert paths.bundle_home() == tmp_path.resolve()


def test_paths_reads_the_builder_name_section(tmp_path, monkeypatch):
    from utils import paths

    project = tmp_path / "app" / "pyproject.toml"
    project.parent.mkdir(parents=True)
    project.write_text('[tool.builder.app]\nname = "Legacy Name"\n', encoding="utf-8")
    module = project.parent / "src" / "utils" / "paths.py"
    module.parent.mkdir(parents=True)
    module.write_text("", encoding="utf-8")
    monkeypatch.setattr(paths, "__file__", str(module))

    assert paths._declared_app_name() == "Legacy Name"


def test_input_lock_reads_the_template_lock_marker(tmp_path, monkeypatch):
    from builder import input_lock as lock_module

    lock = tmp_path / "builder.lock.json"
    lock.write_text('{"format": 5}', encoding="utf-8")
    monkeypatch.setattr(lock_module, "lock_path", lambda: lock)

    assert lock_module._marker(tmp_path, lock.name) == {"format": 5}


def test_egg_loader_reads_the_template_cache_variable(monkeypatch, tmp_path):
    from builder import egg_loader

    monkeypatch.delenv("BUILDER_EGG_CACHE", raising=False)
    monkeypatch.setenv("BUILDER_EGG_CACHE", str(tmp_path / "cache"))
    assert egg_loader._cache_root() == str(tmp_path / "cache")


@pytest.fixture
def build_context():
    """缓存集成测试在显式构建上下文内读取当前应用配置。"""
    from builder.config import BuildContext, use_context

    with use_context(BuildContext.create()) as context:
        yield context


def test_cached_runtime_uses_the_template_marker(tmp_path, monkeypatch, build_context):
    """旧名标记的运行时缓存要照旧命中：否则每次构建重下几百 MB 并解压 zstd。"""
    from builder import runtime

    out = tmp_path / "runtimes" / "linux-arm64" / "3.13.5"
    out.mkdir(parents=True)
    (out / ".builder-runtime.json").write_text(
        json.dumps({
            "format": 1, "provider": "pbs", "tag": "20250723",
            "target": "linux-arm64", "python": runtime.python_version(),
            "sha256": "a" * 64,
        }),
        encoding="utf-8",
    )
    monkeypatch.setattr(runtime, "target_runtime_dir", lambda target: out)
    monkeypatch.setattr(runtime, "pbs_release", lambda: "")

    def unexpected_resolution(*args, **kwargs):
        raise AssertionError("valid cached runtime must not resolve or download inputs")

    monkeypatch.setattr(runtime, "resolve_inputs", unexpected_resolution)
    target = __import__("builder.config", fromlist=["TARGETS"]).TARGETS["linux-arm64"]
    assert runtime.ensure_pbs_runtime(target) == out


def test_cached_sdk_uses_the_template_marker(tmp_path, monkeypatch, build_context):
    from builder import pbs

    out = tmp_path / "sdk"
    out.mkdir()
    (out / ".builder-sdk.json").write_text(
        json.dumps({
            "format": 2, "provider": "pbs", "tag": "20250723",
            "target": "linux-arm64", "python": pbs.python_version(),
        }),
        encoding="utf-8",
    )
    monkeypatch.setattr(pbs, "pbs_sdk_dir", lambda target: out)

    target = __import__("builder.config", fromlist=["TARGETS"]).TARGETS["linux-arm64"]
    assert pbs.ensure_pbs_sdk(target) == out


def test_input_marker_reads_data_and_distinguishes_absence(tmp_path):
    from builder.input_lock import _marker

    (tmp_path / ".builder-runtime.json").write_text('{"source": "pbs"}', encoding="utf-8")
    assert _marker(tmp_path, ".builder-runtime.json") == {"source": "pbs"}
    assert _marker(tmp_path / "empty", ".builder-runtime.json") == {}


def test_repository_keeps_no_stale_old_name(tmp_path):
    """改名的验收线：仓库里只允许「显式兼容旧名」这几处提到旧拼写。"""
    root = Path(__file__).parents[2]
    allowed = {
        "README.md",
        "tools/builder/config.py",
        "tools/builder/egg_loader.py",
        "tools/builder/input_lock.py",
        "tools/builder/wheels.py",
        "app/src/utils/app_home.py",
        "app/src/utils/paths.py",
        "launcher/src/launcher.cpp",
        "tests/integration/test_app_home.py",
        # 上游新增的旧配置迁移回归必须真实使用旧表名，而非产品命名。
        "tests/tools/test_config.py",
    }
    offenders: list[str] = []
    # Git's index includes newly staged files while excluding historical scratch
    # trees and installed dependencies. Scan working-tree contents of those paths.
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=root)
    for name in tracked.decode("utf-8").split("\0"):
        path = root / name
        if not path.is_file() or path.suffix not in {".py", ".cpp", ".h", ".md", ".toml", ".yml", ".json", ".js", ".sh"}:
            continue
        relative = path.relative_to(root).as_posix()
        if relative.startswith((".tmp/", "out/", ".git/", ".cache/", "build/", "dist/", "runtimes/")):
            continue
        if relative in allowed:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        # 工作区根目录由宿主固定，不随改名移动；它的绝对路径出现在历史证据里
        # 是记录而不是命名，替换掉再查。
        #
        # 这个路径是**常量**：CI 的检出根是另一条路径（`/home/agent/work/...`），
        # 只剔除 `str(root)` 时，文档里写死的宿主路径会留下来，被当成残留旧名——
        # 本机跑绿、CI 十二条 job 全红正是这么来的。
        for host_fixed in (str(root), HOST_FIXED_WORKSPACE):
            text = text.replace(host_fixed, "<repo>")
        # Upstream repository provenance is not the installed product name.
        text = text.replace("upper-endcomputer/py_upper", "<upstream>")
        for old in ("py_upper", "PY_UPPER", "PyUpper", "pyupper"):
            if old in text:
                offenders.append(f"{relative}: {old}")
                break
    assert not offenders, offenders

