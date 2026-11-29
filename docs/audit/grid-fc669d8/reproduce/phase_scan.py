# 中文维护说明：实现 phase_scan 对应的产品渲染或验证职责；边界见下方模块说明。
import sys,os,math,json
from pathlib import Path
sys.path.insert(0,str(Path('app/src').resolve()))
from markdown.viewport import TableGridOverlay
from PySide6.QtQuick import QQuickWindow
from PySide6.QtTest import QTest
from PySide6.QtCore import QPointF
original_paint=TableGridOverlay.paint
original_grab=QQuickWindow.grabWindow

def paint(self,p):
 p.translate(0,getattr(self,'_scan_phase',0))
 original_paint(self,p)
TableGridOverlay.paint=paint

def grab(window):
 def walk(o):
  yield o
  for c in o.childItems():yield from walk(c)
 grids=[o for o in walk(window.contentItem()) if o.objectName()=='tableGrid']
 scale=window.devicePixelRatio();theme='light' if 'light' in os.environ['AI_UPPER_QML_SHOT'] else 'dark';color=(230,230,234) if theme=='light' else (47,47,51);out=[]
 for tick in range(-64,65):
  for g in grids:g._scan_phase=tick/64;g._surface.update()
  QTest.qWait(16)
  im=original_grab(window);profiles=[]
  for y in [86.984375,121.421875,155.859375,190.296875,224.734375]:
   ys=list(range(round(y*scale)-3,round(y*scale)+4));rgb=[im.pixelColor(round(590.4*scale),yy).getRgb()[:3] for yy in ys];dist=[sum(abs(a-b) for a,b in zip(c,color)) for c in rgb];profiles.append({'ys':ys,'rgb':rgb,'peak':ys[dist.index(min(dist))]})
  out.append({'phase':tick/64,'profiles':profiles})
 for g in grids:g._scan_phase=0;g._surface.update()
 Path(os.environ['AI_UPPER_QML_SHOT']+'.scan.json').write_text(json.dumps(out))
 return original_grab(window)
QQuickWindow.grabWindow=grab
import main
raise SystemExit(main.run(True))
