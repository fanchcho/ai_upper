# 中文维护说明：实现 shadow_candidates 对应的产品渲染或验证职责；边界见下方模块说明。
from pathlib import Path
import json
from PySide6.QtGui import QGuiApplication
from PySide6.QtQuick import QQuickView
from PySide6.QtCore import QUrl
from PySide6.QtTest import QTest
app=QGuiApplication([]);O=Path('docs/audit/four-49051cf');rows=[]
for dark in [False,True]:
 for phase in [0]:
  for variant,blur,pad,alpha in [("pad53",30 if dark else 24,53,.5 if dark else .12),("blur-1",29 if dark else 23,53,.5 if dark else .12),("blur-2",28 if dark else 22,53,.5 if dark else .12),("alpha8",30 if dark else 24,53,128/255 if dark else 31/255)]:
   p=Path('.tmp/four-49051cf/shadow.qml');p.write_text(f'''import QtQuick
 import "../../app/src/qml" as Prod
 Rectangle {{width:640;height:450;color:"#8f8f8f";Component.onCompleted:Prod.Theme.dark={str(dark).lower()}
 Prod.SoftShadow {{target:card;blur:{blur};pad:{pad};color:Qt.rgba(0,0,0,{alpha})}}
 Rectangle {{id:card;x:{100+phase};y:{50+phase};width:440;height:320;radius:12;color:"white"}}
 Rectangle {{x:10;y:10;width:40;height:40;color:Qt.rgba(0,0,0,{.5 if dark else .12})}} }}''')
   v=QQuickView();v.setSource(QUrl.fromLocalFile(str(p.resolve())));v.show();QTest.qWait(500);im=v.grabWindow();im.save(str(O/f'shadow-candidate-{variant}-{dark}.png'));rows.append({'variant':variant,'dark':dark,'phase':phase,'solid':im.pixelColor(20,20).getRgb(),'tail':[(y,im.pixelColor(320,y).getRgb()) for y in range(375,421)]});v.close()
(O/'shadow-candidates.json').write_text(json.dumps(rows,indent=2))
