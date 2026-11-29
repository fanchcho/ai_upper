"""验证旧版与预发布宿主覆盖不丢失，产品解释器严格遵守固定依赖交集。"""
import json
import pytest
from pip._vendor.packaging.requirements import Requirement
from ci_scope import select_versions


def manifest(*versions):
    """构造官方清单格式，保留和 scope 相同的平台能力边界。"""
    return [dict(version=v, files=[dict(platform='linux', arch='x64', platform_version='22.04')])
            for v in versions]


def test_product_constraints_do_not_drop_builder_versions():
    """复现最新宿主 3.16 与固定 Qt 6.11 不兼容，不能选择未固定的 Qt 最新元数据。"""
    result = select_versions(manifest('3.7.17', '3.10.21', '3.10.22', '3.14.10', '3.15.2', '3.16.0-alpha.2'),
                             [(Requirement('PySide6-Essentials==6.11.0'), '>=3.10,<3.15')])
    assert json.loads(result['versions']) == ['3.7.17', '3.10.22', '3.14.10', '3.15.2', '3.16.0-alpha.2']
    assert json.loads(result['product_versions']) == ['3.10.22', '3.14.10']
    assert result['host'] == '3.16.0-alpha.2'
    assert result['runtime'] == '3.14.10'


def test_active_dependency_intersection_and_markers():
    """条件依赖不能错误限制其他版本；其生效范围内仍必须满足 Requires-Python。"""
    result = select_versions(manifest('3.8.18', '3.9.25', '3.10.22', '3.14.10'), [
        (Requirement('legacy==1; python_version < "3.9"'), '>=3.8,<3.9'),
        (Requirement('model==2'), '>=3.9,<3.14'),
    ])
    assert json.loads(result['product_versions']) == ['3.9.25', '3.10.22']


def test_empty_product_intersection_is_a_failure():
    """产品无可用解释器时 scope 必须失败，不能静默创建空矩阵。"""
    with pytest.raises(AssertionError, match='no official interpreter'):
        select_versions(manifest('3.16.0-alpha.2'), [(Requirement('Qt==1'), '<3.15')])
