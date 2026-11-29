# 中文维护说明：验证 test_task_checkbox_dpi 的既定行为；断言与产品语义一同维护。
"""Native task control bounds in a real scrolled transcript at fractional DPR.

Expected physical bounds come from true Electron screenshots, not a QPainter
oracle. Both themes and both checked states use the shared message fixture.
"""
import json
import os
from pathlib import Path
import subprocess
import sys

import pytest


@pytest.mark.parametrize('scale,expected', [
    (1.25, [[641, 515, 17, 16], [641, 548, 17, 16]]),
    (1.5, [[770, 618, 19, 19], [770, 657, 19, 19]]),
])
def test_scrolled_task_bounds_match_electron(tmp_path, scale, expected):
    script = tmp_path / 'task_probe.py'
    script.write_text('''
import sys, json, math
from pathlib import Path
sys.path[:0] = [str(Path('app/src').resolve()), str(Path('tests/app').resolve())]
import pytest
from PySide6.QtGui import QGuiApplication
from PySide6.QtCore import QPointF, QCoreApplication, QEvent
from test_qml_context_menu import _build_window, _find_item, _pump
from qml_shell_sessions import transcript_markdown
from mvvm.models.chat_models import Message
app = QGuiApplication([])
messages = [Message(**r) for r in json.loads(Path('tests/app/fixtures/body_geometry_messages.json').read_text(encoding="utf-8"))]
result = []
for theme in ['dark', 'light']:
    patch = pytest.MonkeyPatch()
    window, bridge, store, home, ticker, engine = _build_window(Path(sys.argv[1])/theme, patch)
    try:
        window.setProperty('page', 'chat')
        bridge._settings.set_config({'theme':theme})
        bridge._apply_theme()
        view = _find_item(window.contentItem(), 'bodyView')
        bridge._body.set_markdown(transcript_markdown(messages, lang='en'))
        doc = bridge._body.attach(view.property('textDocument'))
        bridge.scrollBottom(); _pump(app, .5)
        image = window.grabWindow(); dpr = window.devicePixelRatio()
        bounds = []
        positions = []
        for item in bridge._body._inline_boxes:
            if item.objectName() != 'taskCheckbox': continue
            p = item.mapToScene(QPointF())
            positions.append([p.x(),p.y()])
            left, top = math.floor((p.x()-3)*dpr), math.floor((p.y()-3)*dpr)
            right, bottom = math.ceil((p.x()+16)*dpr), math.ceil((p.y()+16)*dpr)
            bg = image.pixelColor(left, top)
            pixels = [(x,y) for y in range(top,bottom) for x in range(left,right)
                      if max(abs(a-b) for a,b in zip(image.pixelColor(x,y).getRgb()[:3],bg.getRgb()[:3])) >= 2]
            xs, ys = zip(*pixels)
            bounds.append([min(xs),min(ys),max(xs)-min(xs)+1,max(ys)-min(ys)+1])
        result.append(bounds)
        from markdown.inline import browser_font_metrics
        from markdown.document import TASK_CHECKED_PROPERTY
        from PySide6.QtGui import QRawFont
        metrics = []
        block = doc.begin()
        while block.isValid():
            if block.blockFormat().hasProperty(TASK_CHECKED_PROPERTY):
                font = block.charFormat().font()
                raw = QRawFont.fromFont(font)
                metrics.append([raw.familyName(),raw.pixelSize(),browser_font_metrics(font,dpr)])
            block = block.next()
        print('TASK_DPI '+json.dumps({'theme':theme,'dpr':dpr,'positions':positions,'bounds':bounds,'metrics':metrics}))
    finally:
        ticker.stop(); window.close(); engine.deleteLater()
        QCoreApplication.sendPostedEvents(None,QEvent.DeferredDelete); patch.undo()
print(json.dumps(result))
''')
    env = os.environ | {'QT_SCALE_FACTOR':str(scale), 'QT_QPA_PLATFORM':'offscreen',
                        'QT_QUICK_BACKEND':'software', 'AI_UPPER_HOME':str(tmp_path/'home')}
    run = subprocess.run([sys.executable, str(script), str(tmp_path)], env=env,
                         text=True, capture_output=True, timeout=60)
    assert run.returncode == 0, run.stdout + run.stderr
    assert json.loads(run.stdout.splitlines()[-1]) == [expected, expected], run.stdout
