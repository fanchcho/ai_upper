# 中文维护说明：实现 viewport_candidate 对应的产品渲染或验证职责；边界见下方模块说明。
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path('app/src').resolve()))
from markdown.viewport import TableGridOverlay
from PySide6.QtCore import QPointF,QRectF,Qt
from PySide6.QtGui import QPainter
from fractions import Fraction
original_init=TableGridOverlay.__init__
def resize(self):
 ancestor=self.parentItem()
 while ancestor and not ancestor.inherits('QQuickFlickable'):ancestor=ancestor.parentItem()
 if not ancestor:return
 d=self.window().devicePixelRatio();a=Fraction(d).limit_denominator(64).denominator
 self._surface.setParentItem(ancestor);self._surface.setX(0);self._surface.setY(0);self._surface.setZ(.5)
 self._surface.setWidth(math.ceil(ancestor.width()/a)*a);self._surface.setHeight(math.ceil(ancestor.height()/a)*a);self._surface.update()
def init(self,*a,**k):
 original_init(self,*a,**k)
 self.window().afterAnimating.connect(lambda:resize(self))
def paint(self,p):
 point=self.parentItem().mapToItem(self._surface.parentItem(),QPointF())
 p.setRenderHint(QPainter.Antialiasing);p.setPen(Qt.NoPen)
 x=round(self._col_lines[0]+point.x());y=math.floor(self._row_lines[0]+point.y())
 bottom=math.floor(self._row_lines[-1]+point.y())+1
 for line in self._row_lines:p.fillRect(QRectF(x,math.floor(line+point.y()),self.width(),1),self._color)
 for line in self._col_lines:p.fillRect(QRectF(round(line+point.x()),y,1,bottom-y),self._color)
TableGridOverlay.__init__=init;TableGridOverlay._resize_surface=resize;TableGridOverlay.paint=paint
exec(Path('.tmp/grid-fc669d8/inspect-extra.py').read_text())
