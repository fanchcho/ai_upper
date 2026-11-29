# 中文维护说明：实现 physical_backend 对应的产品渲染或验证职责；边界见下方模块说明。
"""Experimental window-origin grid: one physical QImage, no thin-line rasterizer."""
import math
from utils.qt_compat import QtCore,QtGui,QtQuick
class PhysicalGrid(QtQuick.QQuickPaintedItem):
 def __init__(self,owner):
  super().__init__(owner.window().contentItem());self.owner=owner;self.setZ(100);self.setAcceptedMouseButtons(QtCore.Qt.NoButton);self.image=None;self.boundaries=[];self.signature=None
  self.setParent(owner);owner.window().afterAnimating.connect(self.refresh)
 def refresh(self):
  g=self.owner;w=g.window()
  if w is None:return
  d=w.devicePixelRatio();origin=g.parentItem().mapToScene(QtCore.QPointF());a=g.parentItem()
  while a and not a.inherits('QQuickFlickable'):a=a.parentItem()
  clip=QtCore.QRectF(a.mapToScene(QtCore.QPointF()),a.size()) if a else QtCore.QRectF(0,0,w.width(),w.height())
  signature=(d,origin.x(),origin.y(),w.width(),w.height(),g.width(),g.height(),tuple(g._row_lines),tuple(g._col_lines),g._surface.isVisible())
  self.setVisible(g._surface.isVisible())
  if signature==self.signature:return
  self.signature=signature;self.setWidth(w.width());self.setHeight(w.height());self.image=QtGui.QImage(math.ceil(w.width()*d),math.ceil(w.height()*d),QtGui.QImage.Format_ARGB32_Premultiplied);self.image.fill(0);p=QtGui.QPainter(self.image);p.setClipRect(QtCore.QRectF(clip.x()*d,clip.y()*d,clip.width()*d,clip.height()*d));p.setRenderHint(QtGui.QPainter.Antialiasing,False);self.boundaries=[]
  def band(rect):
   self.boundaries.append([rect.x(),rect.y(),rect.width(),rect.height()])
   for yy in range(math.floor(rect.top()),math.ceil(rect.bottom())):
    cy=max(0,min(yy+1,rect.bottom())-max(yy,rect.top()))
    # Horizontal interior uses whole physical pixels; only edge pixels need
    # two-dimensional coverage. Rasterize once, then copy the image 1:1.
    for xx in range(math.floor(rect.left()),math.ceil(rect.right())):
     cx=max(0,min(xx+1,rect.right())-max(xx,rect.left()));c=QtGui.QColor(g._color);c.setAlphaF(c.alphaF()*cx*cy);p.fillRect(xx,yy,1,1,c)
  for y in g._row_lines:band(QtCore.QRectF((origin.x()+g.x())*d,(origin.y()+math.floor(y))*d,g.width()*d,d))
  for x in g._col_lines:band(QtCore.QRectF((origin.x()+min(round(x),g.x()+g.width()-1))*d,(origin.y()+g.y())*d,d,g.height()*d))
  p.end();self.update()
 def paint(self,p):
  if self.image is not None:
   p.save();p.resetTransform();inverse=p.deviceTransform().inverted()[0];p.setTransform(inverse);p.drawImage(0,0,self.image);p.restore()
