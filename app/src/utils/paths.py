#!/usr/bin/env python
# -*- encoding: utf-8 -*-
'''
@文件    :paths.py
@时间    :2026/09/30 14:13:39
@作者    :FCC
@版本    :1.0
@邮箱    :fanchcho@gmail.com
@说明    :区分源码开发与打包运行的资源路径。安装目录可能只读，不用于保存用户数据。
'''

from __future__ import annotations

import os
import sys
from pathlib import Path

# Exported by the packaged launcher: the directory that holds `runtime/`,
# `site-packages/` and the entry script. Counting parent directories only works
# for the layout of the day; the launcher knows the real answer.
BUNDLE_HOME_ENV = "BUILDER_HOME"

# Exported by the packaged launcher: the application name compiled in at
# packaging time. The launcher cannot read it from its own filename, because
# renaming the executable is supported.
APP_NAME_ENV = "BUILDER_APP_NAME"

# Mirrors the packager's own fallback, for the case where neither a launcher nor
# a pyproject.toml is reachable.
_DEFAULT_APP_NAME = "Upper"


def bundle_home() -> Path | None:
    """读取 launcher 导出的包根目录；源码运行未导出时返回 None。"""
    value = os.environ.get(BUNDLE_HOME_ENV)
    return Path(value).resolve() if value else None


def _module_file() -> Path | None:
    # A merged Cython bundle is registered as a built-in module. CPython gives
    # it the spec origin "built-in" as __file__, which is not a path and has no
    # parent directories to count.
    """返回真实源码文件路径；合并模块的 built-in 来源不能当作文件处理。"""
    value = globals().get("__file__")
    if not value:
        return None
    try:
        path = Path(value).resolve()
    except (OSError, RuntimeError, ValueError):
        return None
    return path if path.is_file() else None


def _project_root() -> Path | None:
    """从源码布局定位应用根目录；内建模块或路径层级不足时返回 None。"""
    module = _module_file()
    if module is None:
        return None
    try:
        return module.parents[2]
    except IndexError:
        return None


def resource_root() -> Path:
    # In development: app/src/utils -> app/resources.
    # In a package: site-packages/utils -> bundled-app/resources.
    """优先采用 launcher 的资源根；源码模式按目录定位，最后回退到可执行文件邻近目录。"""
    home = bundle_home()
    if home is not None:
        return home / "resources"
    project = _project_root()
    if project is not None:
        return project / "resources"
    # A merged bundle has no source path. The executable still lives in the
    # bundle root, which is the best fallback when the launcher export is lost.
    return Path(sys.executable).resolve().parent / "resources"


def app_name() -> str:
    """读取 launcher 导出或应用配置中的展示名，与可执行文件改名无关。

    The user-facing application name.

    The launcher exports it, so a renamed executable still reports the
    configured name. Running from a source tree (tests, `PYTHONPATH=src python
    src/main.py`) there is no launcher, so the name is read from the same
    `[tool.builder.app].name` the packager uses instead of being written twice.
    """
    value = os.environ.get(APP_NAME_ENV, "").strip()
    if value:
        return value
    return _declared_app_name() or _DEFAULT_APP_NAME


def _declared_app_name() -> str | None:
    """用标准 TOML 解析应用名称；源码运行的旧 Python 需要 tomli。"""
    root = _project_root()
    if root is None:
        return None
    project = root / "pyproject.toml"
    if not project.is_file():
        project = root / "pyproject.toml.example"
    if not project.is_file():
        return None
    if sys.version_info >= (3, 11):
        import tomllib
    else:
        import tomli as tomllib
    with project.open("rb") as stream:
        data = tomllib.load(stream)
    for key in ("tool", "builder", "app"):
        data = data.get(key, {})
        if not isinstance(data, dict):
            raise ValueError("[tool.builder.app] must be a table")
    value = data.get("name", _DEFAULT_APP_NAME)
    if (not isinstance(value, str) or not value.strip() or value.strip() in {".", ".."}
            or any(sep in value for sep in ("/", "\\"))):
        raise ValueError("[tool.builder.app].name must be a single application name")
    return value.strip()


def module_file(scope: dict) -> Path | None:
    """The real file behind ``scope["__file__"]``, or ``None`` in a package.

    A merged Cython bundle is registered as a built-in module, so CPython gives
    it the spec origin "built-in" as ``__file__``: not a path, and with no
    parent directories to count. Callers pass their own ``globals()``; counting
    parents from such a value is what failed the Windows 3.8 packaged run
    (``Path("built-in").resolve()`` stays relative there, see
    ``qml_shell._shot_path``).
    """
    value = scope.get("__file__")
    if not value:
        return None
    try:
        path = Path(value).resolve()
    except (OSError, RuntimeError, ValueError):
        return None
    return path if path.is_file() else None


def assets_root() -> Path:
    """Where the seed personas (and any other bundled asset tree) live.

    Development keeps ``app/assets`` next to ``app/src``. A package has no
    source tree at all (the application code ships as one merged extension or
    inside the egg archive, so ``__file__`` is useless), therefore the packager
    copies the tree to ``<bundle>/assets`` — beside ``resources`` — and this
    function reads it from the launcher-exported home. ``DEVA_ASSETS_DIR`` is
    the explicit override used by the parity scripts to point at a different
    build.
    """
    override = os.environ.get(ASSETS_ENV)
    if override:
        return Path(override).resolve()
    # The launcher's export is authoritative, exactly as it is for
    # `resource_root()`: a bundle that is missing its assets must report the
    # packaged location, not silently load a development tree that happens to
    # sit next to the source checkout.
    home = bundle_home()
    if home is not None:
        return home / _ASSETS_MODULE_DIR
    project = _project_root()
    if project is not None:
        return project / _ASSETS_MODULE_DIR
    # A merged bundle has no source path; the executable's directory is the
    # best answer when the launcher export is lost.
    return Path(sys.executable).resolve().parent / _ASSETS_MODULE_DIR

ASSETS_ENV = "DEVA_ASSETS_DIR"
_ASSETS_MODULE_DIR = "assets"
