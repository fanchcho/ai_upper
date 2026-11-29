# 中文维护说明：实现 probe_qml 对应的产品渲染或验证职责；边界见下方模块说明。
import sys,os,json,time
from pathlib import Path
from urllib.parse import unquote
time.time=lambda:1795915200.0
sys.path.insert(0,str(Path('app/src').resolve()))
from PySide6.QtQuick import QQuickWindow
from PySide6.QtCore import QPointF
old=QQuickWindow.grabWindow
def walk(o):
 yield o
 for c in o.childItems():yield from walk(c)
def bbox(o):
 p=o.mapToScene(QPointF(0,0));return [p.x(),p.y(),o.width(),o.height()]
def grab(w):
 rows=[];out=Path(os.environ['AI_UPPER_QML_SHOT'])
 for c in walk(w.contentItem()):
  if not c.objectName().startswith('quickStartCard_'):continue
  key=c.objectName().removeprefix('quickStartCard_');ava=next(o for o in walk(c) if o.property('persona')==key and o.property('compact') is not None)
  im=next(o for o in walk(ava) if o.property('source') is not None)
  src=im.property('source').toString();svg=unquote((ava.property('svgSource') or src).partition(',')[2]);(out.parent/f'{out.stem}-{key}.svg').write_text(svg)
  ancestors=[];p=im
  while p:
   ancestors.append({'type':p.metaObject().className(),'bbox':bbox(p),'clip':p.clip()});p=p.parentItem()
  rows.append({'id':key,'card':bbox(c),'avatar':bbox(ava),'image':bbox(im),'source':src,'compact':ava.property('compact'),'ancestors':ancestors})
 out.with_suffix('.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
 return old(w)
QQuickWindow.grabWindow=grab
import main
raise SystemExit(main.run(True))
