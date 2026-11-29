# 中文维护说明：实现 controls_qt 对应的产品渲染或验证职责；边界见下方模块说明。
import sys,json,hashlib,time,os
from pathlib import Path
sys.path.insert(0,str(Path('app/src').resolve()))
from PySide6.QtGui import QGuiApplication,QColor
from PySide6.QtQuick import QQuickWindow
from PySide6.QtQml import QQmlApplicationEngine
from PySide6.QtCore import QUrl
from mvvm.services.avatar_render import rasterize_avatar
from PySide6.QtGui import QImage,QPainter
R=Path.cwd();O=R/'docs/audit/avatar-8e3ea9f';C=O/'controls';C.mkdir(exist_ok=True)
app=QGuiApplication([]);engine=QQmlApplicationEngine();rows=[]
qml='''import QtQuick
import QtQuick.Window
Window { width: 80; height: 80; visible: true; color: "white"
 property alias sx: pic.x
 property alias sy: pic.y
 property alias sw: pic.width
 property alias sh: pic.height
 property alias src: pic.source
 Image { id: pic; smooth: true; mipmap: true; sourceSize: Qt.size(width,height) }
}'''
engine.loadData(qml.encode());w=engine.rootObjects()[0]
for theme in ['dark','light']:
 dom=json.loads((O/f'deva-8e3ea9f20d-{theme}-quick-seven.json').read_text())
 for row in dom:
  key=row['id'];svgfile=O/f'qml-8e3ea9f20d-{theme}-quick-seven-{key}.svg';svg=svgfile.read_bytes();sha=hashlib.sha256(svg).hexdigest();bg=row['styles'][0]['backgroundColor'];rgb=list(map(int,bg.removeprefix('rgb(').removesuffix(')').split(',')))
  for scale in ([1] if '--page' in sys.argv else [1,2]):
   pixels,x,y=rasterize_avatar(svg,48*scale);imagefile=C/f'paint-{theme}-{key}-{scale}.png';pixels.save(str(imagefile))
   for phase in ([0.75] if '--page' in sys.argv else [0,0.5,1,0.75]):
    px = 0 if '--page' in sys.argv else phase
    suffix = "page" if "--page" in sys.argv else phase
    name=f'{theme}-{key}-{scale}-{suffix}';w.setWidth(80*scale);w.setHeight(80*scale);w.setColor(QColor(*rgb));w.setProperty('sx',(16+px)*scale+x);w.setProperty('sy',(16+phase)*scale+y);w.setProperty('sw',pixels.width());w.setProperty('sh',pixels.height());w.setProperty('src',QUrl.fromLocalFile(str(imagefile)))
    for _ in range(6):app.processEvents();time.sleep(.012)
    out=C/f'qt-{name}.png';w.grabWindow().save(str(out))
    rows.append({'name':name,'id':key,'theme':theme,'scale':scale,'phase':phase,'phase_x':px,'svg':str(svgfile),'sha256':sha,'bg':rgb,'qt':str(out),'browser':str(C/f'browser-{name}.png'),'paintRect':[x,y,pixels.width(),pixels.height()]})
(C/('matrix-page.json' if '--page' in sys.argv else 'matrix.json')).write_text(json.dumps(rows,indent=2));w.close();print(len(rows),'Qt controls')
