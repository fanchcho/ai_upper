# 中文维护说明：实现 raster 对应的产品渲染或验证职责；边界见下方模块说明。
from pathlib import Path
import json
from PySide6.QtGui import QGuiApplication,QImage,QPainter,QPainterPath,QColor,QPen,QFont,QRawFont,QGlyphRun
from PySide6.QtCore import QPointF,QRectF,QByteArray
from PySide6.QtSvg import QSvgRenderer
app=QGuiApplication([]);O=Path('docs/audit/last-70ab144');rows=[]
for scale in [1,2]:
 for phase in [0,.5,1]:
  for mode in ['path','svg','font','raw']:
   im=QImage(80*scale,30*scale,QImage.Format_ARGB32);im.fill(QColor('white'));p=QPainter(im);p.scale(scale,scale);p.setRenderHint(QPainter.Antialiasing);p.translate(phase,phase)
   if mode in ['path','svg']:
    if mode=='path':
     path=QPainterPath(QPointF(2.5,6.5));path.lineTo(5.3,9.1);path.lineTo(10.5,3);p.setPen(QPen(QColor('#3b3b3b'),2));p.drawPath(path)
    else:
     svg=b'<svg xmlns="http://www.w3.org/2000/svg" width="80" height="30"><path d="M2.5 6.5 L5.3 9.1 L10.5 3" fill="none" stroke="#3b3b3b" stroke-width="2" stroke-linecap="square" stroke-linejoin="bevel"/></svg>'
     QSvgRenderer(QByteArray(svg)).render(p,QRectF(0,0,80,30))
   else:
    font=QFont('DejaVu Sans');font.setPixelSize(13);p.setFont(font);p.setPen(QColor('#202020'))
    if mode=='font':p.drawText(QPointF(3,20),'Hg')
    else:
     raw=QRawFont.fromFont(font);ids=raw.glyphIndexesForString('Hg');adv=raw.advancesForGlyphIndexes(ids);positions=[];x=0
     for a in adv:positions.append(QPointF(x,0));x+=a.x()
     run=QGlyphRun();run.setRawFont(raw);run.setGlyphIndexes(ids);run.setPositions(positions);p.drawGlyphRun(QPointF(3,20),run)
     rows.append({'scale':scale,'phase':phase,'font':raw.familyName(),'glyph_ids':ids,'advances':[[a.x(),a.y()] for a in adv]})
   p.end();im.save(str(O/f'control-{mode}-{scale}-{phase}.png'))
(O/'raster-data.json').write_text(json.dumps(rows,indent=2))
