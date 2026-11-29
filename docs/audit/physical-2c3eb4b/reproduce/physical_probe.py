# 中文维护说明：实现 physical_probe 对应的产品渲染或验证职责；边界见下方模块说明。
import sys,os,json
from pathlib import Path
sys.path[:0]=[str(Path('app/src').resolve()),str(Path('.tmp/physical-2c3eb4b').resolve())]
from markdown.viewport import TableGridOverlay
from physical_backend import PhysicalGrid
from utils.qt_compat import QtQuick
init=TableGridOverlay.__init__
def create(self,*a,**k):
 init(self,*a,**k);self._physical=PhysicalGrid(self)
TableGridOverlay.__init__=create
TableGridOverlay.paint=lambda self,p:None
window_grab_before_physical=QtQuick.QQuickWindow.grabWindow

def grab(w):
 def walk(x):
  yield x
  for c in x.childItems():yield from walk(c)
 for g in [x for x in walk(w.contentItem()) if x.objectName()=='tableGrid']:
  s=g._physical;s.refresh()
  if s.image:
   path=os.environ['AI_UPPER_QML_SHOT'];s.image.save(path+'.physical.png');Path(path+'.boundaries.json').write_text(json.dumps({'boundaries':s.boundaries,'signature':s.signature,'size':[s.image.width(),s.image.height()]}))
 return window_grab_before_physical(w)
QtQuick.QQuickWindow.grabWindow=grab
exec(Path('.tmp/physical-2c3eb4b/grid_probe.py').read_text().replace("rule=os.environ.get('GRID_RULE','floor')","rule='floor'"))
