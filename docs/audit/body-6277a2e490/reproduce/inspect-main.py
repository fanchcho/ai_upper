# 中文维护说明：实现 inspect-main 对应的产品渲染或验证职责；边界见下方模块说明。
import sys,os,json,time
time.time=lambda:1795915200.0
from pathlib import Path
sys.path.insert(0,str(Path('app/src').resolve()))
import qml_shell
from PySide6.QtQuick import QQuickWindow
from PySide6.QtCore import QPointF
old=QQuickWindow.grabWindow
def grab(w):
 b=w.findChild(__import__('PySide6.QtCore',fromlist=['QObject']).QObject,'body')
 def walk(o):
  yield o
  for c in o.childItems():yield from walk(c)
 rows=[]
 for o in walk(w.contentItem()):
  if o.objectName() or o.property('text'):
   pt=o.mapToScene(QPointF(0,0));rows.append({'name':o.objectName(),'text':str(o.property('text') or '')[:160],'x':pt.x(),'y':pt.y(),'w':o.width(),'h':o.height(),'visible':o.isVisible()})
 for o in walk(w.contentItem()):
  if o.objectName()=='bodyView':
   doc=o.property('textDocument').textDocument();layout=doc.documentLayout();origin=o.mapToScene(QPointF(0,0));bs=[];b=doc.begin()
   while b.isValid():
    r=layout.blockBoundingRect(b);bs.append({'text':b.text(),'x':r.x()+origin.x(),'y':r.y()+origin.y(),'w':r.width(),'h':r.height(),'line_height':b.blockFormat().lineHeight(),'font':b.charFormat().font().toString(),'font_metrics':{k:getattr(__import__('PySide6.QtGui',fromlist=['QFontMetricsF']).QFontMetricsF(b.charFormat().font()),k)() for k in ['ascent','descent','height','xHeight']},'lines':[{'y':b.layout().lineAt(j).y(),'ascent':b.layout().lineAt(j).ascent(),'descent':b.layout().lineAt(j).descent(),'height':b.layout().lineAt(j).height()} for j in range(b.layout().lineCount())]});b=b.next()
   def frames(f):
    result=[]
    for c in f.childFrames():
     r=layout.frameBoundingRect(c);result.append({'quote':c.format().boolProperty(0x100002),'x':r.x()+origin.x(),'y':r.y()+origin.y(),'w':r.width(),'h':r.height(),'children':frames(c)})
    return result
   Path(os.environ['AI_UPPER_QML_SHOT']+'.blocks.json').write_text(json.dumps({'blocks':bs,'frames':frames(doc.rootFrame())},ensure_ascii=False,indent=2));Path(os.environ['AI_UPPER_QML_SHOT']+'.html').write_text(doc.toHtml())
 Path(os.environ['AI_UPPER_QML_SHOT']+'.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
 return old(w)
QQuickWindow.grabWindow=grab
import main
raise SystemExit(main.run(True))
