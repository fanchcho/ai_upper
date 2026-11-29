# 中文维护说明：实现 stroke_candidate 对应的产品渲染或验证职责；边界见下方模块说明。
import sys
from pathlib import Path
sys.path.insert(0,str(Path('app/src').resolve()))
from markdown.viewport import TableGridOverlay
from PySide6.QtCore import QPointF,Qt
from PySide6.QtGui import QPen
original_paint=TableGridOverlay.paint
class Stroke:
 def __init__(self,p):self.p=p
 def __getattr__(self,k):return getattr(self.p,k)
 def fillRect(self,r,color):
  p=self.p;p.save();p.setPen(QPen(color,1,Qt.SolidLine,Qt.FlatCap));p.setBrush(Qt.NoBrush)
  if r.height()==1:p.drawLine(QPointF(r.left(),r.center().y()),QPointF(r.right(),r.center().y()))
  else:p.drawLine(QPointF(r.center().x(),r.top()),QPointF(r.center().x(),r.bottom()))
  p.restore()
def paint(self,p):original_paint(self,Stroke(p))
TableGridOverlay.paint=paint
exec(Path('.tmp/grid-fc669d8/inspect-extra.py').read_text())
