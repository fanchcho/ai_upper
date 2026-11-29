# 中文维护说明：实现 checkbox-paint 对应的产品渲染或验证职责；边界见下方模块说明。
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path('app/src').resolve()))
from utils.qt_compat import QtGui,QtCore,QtQuick
from markdown.inline import TaskCheckbox
app=QtGui.QGuiApplication([]);out=Path('docs/audit/body-6277a2e490');parent=QtQuick.QQuickItem()
for dark in [True,False]:
 for checked in [True,False]:
  item=TaskCheckbox(parent,QtCore.QRectF(0,0,13,13),checked,dark)
  for shift in [0,.5,1]:
   im=QtGui.QImage(20,20,QtGui.QImage.Format_ARGB32);im.fill(QtGui.QColor('#1e1e20' if dark else '#ffffff'))
   p=QtGui.QPainter(im);p.translate(3+shift,3+shift);item.paint(p);p.end();im.save(str(out/f'qt-task-control-{dark}-{checked}-{shift}.png'))
print('Qt',QtCore.qVersion(),'13x13, outer radius 2, 1px stroke, shifts 0/0.5/1; generated without glyph/font changes')
