# 中文维护说明：实现 complex-qt 对应的产品渲染或验证职责；边界见下方模块说明。
from pathlib import Path
from PySide6.QtGui import QGuiApplication,QImage,QPainter,QColor,QFont,QTextLayout
from PySide6.QtCore import QRectF,QPointF,QByteArray
from PySide6.QtSvg import QSvgRenderer
app=QGuiApplication([]);O=Path('docs/audit/last-70ab144')
for scale in [1,2]:
 for phase in [0,.5,1]:
  for mode in ['svg','font','raw']:
   im=QImage(160*scale,80*scale,QImage.Format_ARGB32);im.fill(QColor('white'));p=QPainter(im);p.scale(scale,scale);p.translate(phase,phase)
   if mode=='svg':QSvgRenderer('app/src/qml/assets/deva-icon.svg').render(p,QRectF(0,0,56,56))
   else:
    f=QFont();f.setFamilies(['DejaVu Sans','Noto Sans CJK SC']);f.setPixelSize(14);p.setFont(f);p.setPen(QColor('#202020'))
    if mode=='font':p.drawText(QPointF(3,30),'Hg中文')
    else:
     layout=QTextLayout('Hg中文',f);layout.beginLayout();line=layout.createLine();line.setLineWidth(150);layout.endLayout()
     for run in layout.glyphRuns():p.drawGlyphRun(QPointF(3,30-line.ascent()),run)
   p.end();im.save(str(O/f'complex-{mode}-{scale}-{phase}.png'))
