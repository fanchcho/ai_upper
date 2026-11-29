# 中文维护说明：实现 native-qt 对应的产品渲染或验证职责；边界见下方模块说明。
from pathlib import Path
import sys
sys.path.insert(0,str(Path('app/src').resolve()))
from PySide6.QtGui import QGuiApplication,QImage,QPainter,QColor
from PySide6.QtQuick import QQuickItem
from PySide6.QtCore import QRectF
from markdown.inline import TaskCheckbox
app=QGuiApplication([]);parent=QQuickItem();O=Path('docs/audit/last-70ab144')
for dark in [True,False]:
 for checked in [True,False]:
  item=TaskCheckbox(parent,QRectF(0,0,13,13),checked,dark)
  for scale in [1,2]:
   for phase in [0,.5,1]:
    im=QImage(80*scale,30*scale,QImage.Format_ARGB32);im.fill(QColor('#1e1e20' if dark else 'white'));p=QPainter(im);p.scale(scale,scale);p.translate(phase,phase);item.paint(p);p.end();im.save(str(O/f'qt-native-{str(dark).lower()}-{str(checked).lower()}-{scale}-{phase}.png'))
