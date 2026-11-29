# 中文维护说明：实现 probe_clip 对应的产品渲染或验证职责；边界见下方模块说明。
from PySide6.QtGui import QGuiApplication,QImage,QPainter
from PySide6.QtSvg import QSvgRenderer
from PySide6.QtCore import QRectF
import json
from pathlib import Path
app=QGuiApplication([]);O=Path('docs/audit/avatar-8e3ea9f')
svg=b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><defs><clipPath id="c"><circle cx="24" cy="24" r="24"/></clipPath></defs><g id="content" clip-path="url(#c)"><rect width="48" height="48" fill="red"/></g></svg>'
(O/'clip-control.svg').write_bytes(svg);r=QSvgRenderer(svg);im=QImage(48,48,QImage.Format_RGBA8888);im.fill(0);p=QPainter(im);r.render(p);p.end();im.save(str(O/'clip-control-qt.png'));rect=r.boundsOnElement('content');(O/'clip-control.json').write_text(json.dumps({'valid':r.isValid(),'cornerRGBA':im.pixelColor(0,0).getRgb(),'bounds':[rect.x(),rect.y(),rect.width(),rect.height()]}));print((O/'clip-control.json').read_text())
