"""复制应用门禁只读取跳过原因；文件名不能冒充缺基座的原因。"""
import xml.etree.ElementTree as ET

import pytest
from check_app_tests import _skip_requires_base


@pytest.mark.parametrize('reason,forbidden', [
    ('这些用例依赖 POSIX shell 与进程组', False),
    ('POSIX ownership checks require POSIX', False),
    ('requires tools from the base', True),
    ('缺少 builder，跳过', True),
    ('需要基座 launcher', True),
])
def test_skip_reason_is_independent_of_test_filename(reason, forbidden):
    skipped = ET.Element('skipped', type='pytest.skip', message=reason)
    skipped.text = 'C:\\repo\\tests\\app\\test_tools_full.py:358: ' + reason
    assert _skip_requires_base(skipped) is forbidden
