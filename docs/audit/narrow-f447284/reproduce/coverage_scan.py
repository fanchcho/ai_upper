# 中文维护说明：实现 coverage_scan 对应的产品渲染或验证职责；边界见下方模块说明。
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
 for g in grids:g._surface.setVisible(False)
 QTest.qWait(32);background=original_grab(window)
 for g in grids:g._surface.setVisible(True)
 for tick in range(-64,65):
  for g in grids:g._scan_phase=tick/64;g._surface.update()
  QTest.qWait(16)
  im=original_grab(window);profiles=[]
  for y in [86.984375,121.421875,155.859375,190.296875,224.734375]:
   ys=list(range(round(y*scale)-3,round(y*scale)+4));rgb=[im.pixelColor(round(590.4*scale),yy).getRgb()[:3] for yy in ys];bg=[background.pixelColor(round(590.4*scale),yy).getRgb()[:3] for yy in ys];coverage=[]
   for fg,b in zip(rgb,bg):
    d=[x-z for x,z in zip(color,b)];den=sum(x*x for x in d);coverage.append(sum((x-z)*d0 for x,z,d0 in zip(fg,b,d))/den if den else 0)
   profiles.append({'ys':ys,'rgb':rgb,'borderless':bg,'coverage':coverage,'peak':ys[coverage.index(max(coverage))]})
  out.append({'phase':tick/64,'profiles':profiles})
 for g in grids:g._scan_phase=0;g._surface.update()
 Path(os.environ['AI_UPPER_QML_SHOT']+'.scan.json').write_text(json.dumps(out))
 return original_grab(window)
QQuickWindow.grabWindow=grab
import main
raise SystemExit(main.run(True))
