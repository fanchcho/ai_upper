"""分别解析构建器宿主矩阵和由产品固定依赖决定的完整测试矩阵。"""
import json
import os
from pathlib import Path
import urllib.request

from pip._vendor.packaging.markers import default_environment
from pip._vendor.packaging.requirements import Requirement
from pip._vendor.packaging.specifiers import SpecifierSet
from pip._vendor.packaging.version import Version


def select_versions(manifest, constraints):
    """保留每个官方次版本；产品仅选择所有生效依赖均支持的解释器。"""
    available = {}
    for item in manifest:
        version = Version(item['version'])
        if any(f['platform'] == 'linux' and f['arch'] == 'x64'
               and f.get('platform_version') == '22.04' for f in item['files']):
            minor = version.release[:2]
            if minor not in available or version > Version(available[minor]):
                available[minor] = item['version']
    versions = [available[key] for key in sorted(available)]
    assert versions, 'official runner installation manifest is empty'
    product = []
    for value in versions:
        version = Version(value)
        environment = default_environment()
        environment.update(python_version='.'.join(map(str, version.release[:2])),
                           python_full_version=str(version))
        supported = True
        for requirement, requires_python in constraints:
            if requirement.marker and not requirement.marker.evaluate(environment):
                continue
            if not SpecifierSet(requires_python).contains(version, prereleases=True):
                supported = False
                break
        if supported:
            product.append(value)
    assert product, 'no official interpreter satisfies the pinned product dependencies'
    return dict(full='true', versions=json.dumps(versions),
                product_versions=json.dumps(product), host=versions[-1], runtime=product[-1])


def _json(url):
    """读取公开发行元数据；网络失败直接让 scope 失败，不猜版本。"""
    with urllib.request.urlopen(url, timeout=60) as response:
        return json.load(response)


def main():
    """按 requirements 的实际 pin 查元数据，写出可审计的矩阵与选择依据。"""
    manifest = _json('https://raw.githubusercontent.com/actions/python-versions/main/versions-manifest.json')
    constraints = []
    evidence = []
    root = Path(__file__).resolve().parents[1]
    for line in (root / 'app/requirements.txt').read_text(encoding='utf-8').splitlines():
        if not line.strip() or line.lstrip().startswith('#'):
            continue
        requirement = Requirement(line)
        pins = list(requirement.specifier)
        assert len(pins) == 1 and pins[0].operator == '==', 'product dependency must be pinned: ' + line
        url = 'https://pypi.org/pypi/' + requirement.name + '/' + pins[0].version + '/json'
        info = _json(url)['info']
        requires_python = info.get('requires_python') or ''
        constraints.append((requirement, requires_python))
        evidence.append(dict(requirement=line, requires_python=requires_python, source=url))
    values = select_versions(manifest, constraints)
    with open(os.environ['GITHUB_OUTPUT'], 'a', encoding='utf-8') as output:
        for key, value in values.items():
            output.write(key + '=' + value + '\n')
    print(json.dumps(dict(values, dependencies=evidence), indent=2))


if __name__ == '__main__':
    main()
