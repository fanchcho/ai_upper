# 中文维护说明：实现 shadow 对应的产品渲染或验证职责；边界见下方模块说明。
from pathlib import Path
import json
from PySide6.QtGui import QGuiApplication
from PySide6.QtQuick import QQuickView
from PySide6.QtCore import QUrl
from PySide6.QtTest import QTest
app=QGuiApplication([]);O=Path('docs/audit/recheck-a2d6365');rows=[]
for phase in [0,.5,1]:
 p=Path('.tmp/recheck-a2d6365/shadow.qml');p.write_text(f'''import QtQuick
import "../../app/src/qml" as Prod
Rectangle {{width:640;height:450;color:"#8f8f8f";Component.onCompleted:Prod.Theme.dark=false
Prod.SoftShadow {{target:card}}
Rectangle {{id:card;x:{100+phase};y:{50+phase};width:440;height:320;radius:12;color:"white"}}
Rectangle {{x:10;y:10;width:40;height:40;color:Qt.rgba(0,0,0,.12)}} }}''')
 v=QQuickView();v.setSource(QUrl.fromLocalFile(str(p.resolve())));v.show();QTest.qWait(500);im=v.grabWindow();im.save(str(O/f'shadow-qml-{phase}.png'));rows.append({'phase':phase,'solid':im.pixelColor(20,20).getRgb(),'tail':[(y,im.pixelColor(320,y).getRgb()) for y in range(370,411)]});v.close()
(O/'shadow-qml.json').write_text(json.dumps(rows,indent=2))
