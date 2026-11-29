# 中文维护说明：实现 vector_qt 对应的产品渲染或验证职责；边界见下方模块说明。
import sys,json,hashlib,xml.etree.ElementTree as ET
from pathlib import Path
ET.register_namespace('', 'http://www.w3.org/2000/svg')
sys.path.insert(0,str(Path('app/src').resolve()))
from PySide6.QtGui import QGuiApplication,QImage,QColor,QPainter
from mvvm.services.avatar_render import rasterize_avatar
R=Path.cwd();O=R/'docs/audit/avatar-8e3ea9f';C=O/'controls';app=QGuiApplication([]);rows=[]
for theme in ['dark','light']:
 for row in json.loads((O/f'deva-8e3ea9f20d-{theme}-quick-seven.json').read_text()):
  key=row['id'];bg=list(map(int,row['styles'][0]['backgroundColor'][4:-1].split(',')))
  for scale in [1,2]:
   for phase in [0,0.5,1]:
    root=ET.parse(O/f'qml-8e3ea9f20d-{theme}-quick-seven-{key}.svg').getroot()
    # Move the SVG sample origin itself, so integer-snapped outer boxes cannot erase the half-pixel phase.
    root.set('viewBox',f'{4-(16+phase)*1.5} {12-(16+phase)*1.5} 120 120')
    svg=ET.tostring(root);name=f'vector-{theme}-{key}-{scale}-{phase}';source=C/(name+'.svg');source.write_bytes(svg)
    pixels,x,y=rasterize_avatar(svg,80*scale);im=QImage(80*scale,80*scale,QImage.Format_ARGB32_Premultiplied);im.fill(QColor(*bg));p=QPainter(im);p.drawImage(x,y,pixels);p.end();outfile=C/f'qt-{name}.png';im.save(str(outfile))
    rows.append({'name':name,'id':key,'theme':theme,'scale':scale,'phase':phase,'offset':0,'avatarSize':80,'svg':str(source),'sha256':hashlib.sha256(svg).hexdigest(),'bg':bg,'qt':str(outfile),'browser':str(C/f'browser-{name}.png')})
(C/'matrix-vector.json').write_text(json.dumps(rows,indent=2));print('84 vector phases')
