# 中文维护说明：模块职责 — draft_evidence
import os,sys,json
from pathlib import Path
sys.path[:0]=['scripts/parity','app/src','tests/app']
from feature_parity_evidence import *
from test_qml_shell import text_stream
from qml_shell import _pump
from PySide6.QtCore import QPointF, QMimeData, QCoreApplication
from PySide6.QtGui import QDragEnterEvent, QDropEvent
app=QGuiApplication([])
from PySide6.QtGui import QFontDatabase
QFontDatabase.addApplicationFont(str(ROOT / ".tmp/theme-settings/NotoSansCJKsc-Regular.otf"))
rows=[]
evidence_home=Path(os.environ["AI_UPPER_HOME"])
for theme in ['dark','light']:
 tmp=evidence_home/theme
 w,b,s,t,e,h=build(tmp,theme,text_stream('ok'),sessions=('s-1','s-2'))
 field=find_item(w.contentItem(),'inputField')
 def click(x,y):
  QTest.mouseClick(w,Qt.LeftButton,Qt.NoModifier,QPoint(x,y));_pump(app,lambda:False,.25)
 def rowclick(i):
  item=find_item(w.contentItem(),'threadRow'+str(i));pt=item.mapToScene(QPointF(40,20));click(round(pt.x()),round(pt.y()))
 def type_text(text):
  for ch in text: QTest.keyClick(w,ch)
 # Select rows through the actual sidebar and type through the focused editor.
 rowclick(0)
 first=w.property('activeId')
 p=field.mapToScene(QPointF(30,25));click(round(p.x()),round(p.y()))
 type_text('draft one');_pump(app,lambda:False,.1)
 note=tmp/'draft-attachment.txt';note.write_text('draft attachment evidence')
 mime=QMimeData();mime.setUrls([QUrl.fromLocalFile(str(note))])
 QCoreApplication.sendEvent(w,QDragEnterEvent(QPoint(400,400),Qt.CopyAction,mime,Qt.LeftButton,Qt.NoModifier))
 QCoreApplication.sendEvent(w,QDropEvent(QPointF(400,400),Qt.CopyAction,mime,Qt.LeftButton,Qt.NoModifier))
 _pump(app,lambda:False,.2)
 rowclick(1)
 assert not w.property('pendingFiles').toVariant()
 second=w.property('activeId')
 assert first and second and first!=second,(first,second)
 empty=field.property('text')
 click(round(p.x()),round(p.y()));type_text('draft two')
 rowclick(0)
 restored=field.property('text')
 files=w.property('pendingFiles').toVariant()
 assert len(files)==1 and Path(files[0]).name=='draft-attachment.txt',files
 assert note.read_text()=='draft attachment evidence'
 shot(w,Path('out/feature-review')/f'drafts-{theme}.png')
 rows.append(dict(theme=theme,first=first,second=second,second_initial=empty,restored=restored,attachment=files))
 t.stop();w.close();e.deleteLater()
Path('out/feature-review/drafts.json').write_text(json.dumps(rows,indent=2))
assert all(r['second_initial']=='' and r['restored']=='draft one' for r in rows),rows
