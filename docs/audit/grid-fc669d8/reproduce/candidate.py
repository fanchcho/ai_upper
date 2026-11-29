# 中文维护说明：实现 candidate 对应的产品渲染或验证职责；边界见下方模块说明。
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path('app/src').resolve()))
from markdown.viewport import TableGridOverlay
from PySide6.QtCore import QPointF,QRectF,Qt
from PySide6.QtGui import QPainter
original_resize=TableGridOverlay._resize_surface

def resize(self):
 original_resize(self)
 d=self.window().devicePixelRatio();p=self.mapToScene(QPointF())
 self._surface.setX(self._surface.x()+math.floor(p.x()*d)/d-p.x())
 self._surface.setY(self._surface.y()+math.floor(p.y()*d)/d-p.y())

def paint(self,p):
 p.setRenderHint(QPainter.Antialiasing);p.translate(-self._surface.x(),-self._surface.y());p.setPen(Qt.NoPen)
 for y in self._row_lines:p.fillRect(QRectF(0,math.floor(y)-self.y(),self.width(),1),self._color)
 for x in self._col_lines:p.fillRect(QRectF(min(round(x)-self.x(),self.width()-1),0,1,self.height()),self._color)
original_init=TableGridOverlay.__init__
def init(self,*a,**k):
 original_init(self,*a,**k)
 self.window().afterAnimating.connect(lambda:resize(self))
TableGridOverlay.__init__=init
TableGridOverlay._resize_surface=resize
TableGridOverlay.paint=paint
exec(Path('.tmp/grid-fc669d8/inspect-extra.py').read_text())
