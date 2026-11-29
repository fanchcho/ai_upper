# 中文维护说明：实现 alpha2_candidate 对应的产品渲染或验证职责；边界见下方模块说明。
import sys,os,math
from pathlib import Path
sys.path.insert(0,str(Path('app/src').resolve()))
from markdown.viewport import TableGridOverlay
from utils.qt_compat import QtCore,QtGui
original=TableGridOverlay.paint

def paint(self,p):
 # Direct physical pixel coverage. The item-local band is transformed once
 # through the painter device matrix; no QPainter thin-line AA is used.
 p.translate(-self._surface.x(),-self._surface.y())
 scale=self.window().devicePixelRatio();origin=os.environ.get('ORIGIN','scene')
 if origin!='scene':
  a=self.parentItem()
  while a and not a.inherits('QQuickFlickable'):a=a.parentItem()
  point=(a.property('contentItem') if origin=='content' else a).mapToScene(QtCore.QPointF())
  p.translate(0,math.floor(point.y()*scale)/scale-point.y())
 transform=p.deviceTransform();p.save();p.resetTransform();p.setRenderHint(QtGui.QPainter.Antialiasing,False);inverse=p.deviceTransform().inverted()[0]
 for y in self._row_lines:
  rect=transform.mapRect(QtCore.QRectF(0,math.floor(y)-self.y(),self.width(),1))
  for yy in range(math.floor(rect.top()),math.ceil(rect.bottom())):
   alpha=max(0,min(yy+1,rect.bottom())-max(yy,rect.top()))
   color=QtGui.QColor(self._color);color.setAlphaF(color.alphaF()*alpha)
   # Reset transform retains DPR; convert the device strip back to logical.
   p.fillRect(inverse.mapRect(QtCore.QRectF(rect.x(),yy,rect.width(),1)),color)
 p.restore()
TableGridOverlay.paint=paint
# Reuse exact transparent-border readback, with this candidate as baseline.
exec(Path('.tmp/finish-a4a5b3c/grid_probe.py').read_text().replace("rule=os.environ.get('GRID_RULE','floor')","rule='floor'"))
