# 中文维护说明：验证 test_qml_shadow_dpi 的既定行为；断言与产品语义一同维护。
"""Same-input Electron shadow tails at three DPRs and CSS phases.

The fixture is sampled from Electron 33 / Chromium 130 on a #8f8f8f ground,
440x320 white card (radius 12), using the unchanged light/dark CSS shadows.
Provenance and complete images: docs/audit/converge-e30e347.
"""
import json
import os
from pathlib import Path
import subprocess
import sys

import pytest


@pytest.mark.parametrize('scale', [1, 1.25, 1.5])
def test_physical_shadow_tail_matches_electron(tmp_path, scale):
    fixture = Path(__file__).with_name('fixtures') / 'shadow_tail_electron.json'
    expected = [r for r in json.loads(fixture.read_text()) if r['scale'] == scale]
    script = tmp_path / 'shadow_probe.py'
    script.write_text('''
import json, sys
from pathlib import Path
from PySide6.QtGui import QGuiApplication
from PySide6.QtQuick import QQuickView
from PySide6.QtCore import QUrl
from PySide6.QtTest import QTest
app = QGuiApplication([])
rows = json.loads(Path(sys.argv[1]).read_text())
module = Path('app/src/qml').resolve().as_uri()
result = []
for row in rows:
    dark, phase = row['dark'], row['phase']
    qml = Path(sys.argv[1]).with_suffix('.qml')
    qml.write_text(f\'''import QtQuick
import "{module}" as Prod
Rectangle {{width:640;height:450;color:"#8f8f8f"
Component.onCompleted: Prod.Theme.dark={str(dark).lower()}
Prod.SoftShadow {{id:shadow;objectName:"shadow";target:card}}
Rectangle {{id:card;x:{100+phase};y:{50+phase};width:440;height:320;radius:12;color:"white"}}
}}\''')
    view = QQuickView(); view.setSource(QUrl.fromLocalFile(str(qml))); view.show()
    QTest.qWait(600)
    image = view.grabWindow(); scale = row['scale']
    result.append([image.pixelColor(round(320*scale),round(y*scale)).red() for y in range(375,421)])
    view.close()
print(json.dumps(result))
''')
    inputs = tmp_path / 'inputs.json'
    inputs.write_text(json.dumps(expected))
    env = os.environ | {'QT_SCALE_FACTOR': str(scale), 'QT_QPA_PLATFORM': 'offscreen',
                        'QT_QUICK_BACKEND': 'software', 'AI_UPPER_HOME': str(tmp_path / 'home')}
    run = subprocess.run([sys.executable, str(script), str(inputs)], env=env,
                         text=True, capture_output=True, timeout=60)
    assert run.returncode == 0, run.stdout + run.stderr
    actual = json.loads(run.stdout.splitlines()[-1])
    for row, values in zip(expected, actual):
        differences = [abs(a-b) for a,b in zip(row['values'],values)]
        assert max(differences) <= 1, (scale,row['dark'],row['phase'],differences)
