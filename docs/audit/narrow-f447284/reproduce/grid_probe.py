# 中文维护说明：实现 grid_probe 对应的产品渲染或验证职责；边界见下方模块说明。
import sys,os,math,json,inspect,textwrap
from pathlib import Path
sys.path.insert(0,str(Path('app/src').resolve()))
from markdown.viewport import TableGridOverlay
from PySide6.QtQuick import QQuickWindow
from PySide6.QtTest import QTest
from PySide6.QtCore import QPointF
import markdown.viewport as m
rule=os.environ.get('GRID_RULE','floor')
source=textwrap.dedent(inspect.getsource(TableGridOverlay.paint))
if rule in ('density2','density4','contentdensity2','contentdensity4'):
 from PySide6.QtCore import QSize
 original_resize=TableGridOverlay._resize_surface
 def resize(self):
  original_resize(self)
  factor=int(rule[-1]);self._surface.setTextureSize(QSize(round(self._surface.width()*factor),round(self._surface.height()*factor)))
 TableGridOverlay._resize_surface=resize
 if rule.startswith('content'):
  source=source.replace('point = ancestor.mapToScene(QtCore.QPointF())', "point = ancestor.property('contentItem').mapToScene(QtCore.QPointF())")
  scope=dict(m.__dict__);exec(source,scope);TableGridOverlay.paint=scope['paint']
elif rule=='content':
 source=source.replace('point = ancestor.mapToScene(QtCore.QPointF())', "point = ancestor.property('contentItem').mapToScene(QtCore.QPointF())")
 scope=dict(m.__dict__);exec(source,scope);TableGridOverlay.paint=scope['paint']
elif rule!='floor':
 source=source.replace('math.floor(point.x()*scale)',f'{rule}(point.x()*scale)').replace('math.floor(point.y()*scale)',f'{rule}(point.y()*scale)')
 scope=dict(m.__dict__);scope['ceil']=math.ceil;exec(source,scope);TableGridOverlay.paint=scope['paint']
original=QQuickWindow.grabWindow

def grab(w):
 def walk(o):
  yield o
  for c in o.childItems():yield from walk(c)
 grids=[x for x in walk(w.contentItem()) if x.objectName()=='tableGrid']
 normal=original(w)
 for g in grids:g._surface.setVisible(False)
 QTest.qWait(32);bg=original(w)
 for g in grids:g._surface.setVisible(True)
 QTest.qWait(32)
 path=os.environ['AI_UPPER_QML_SHOT'];bg.save(path+'.borderless.png');s=w.devicePixelRatio();theme='light' if 'light' in path else 'dark';color=(230,230,234) if theme=='light' else (47,47,51);rows=[]
 for y in [86.984375,121.421875,155.859375,190.296875,224.734375]:
  samples=[]
  for yy in range(round(y*s)-3,round(y*s)+4):
   a=normal.pixelColor(round(590.4*s),yy).getRgb()[:3];b=bg.pixelColor(round(590.4*s),yy).getRgb()[:3];d=[c-z for c,z in zip(color,b)];den=sum(c*c for c in d);v=sum((a0-b0)*d0 for a0,b0,d0 in zip(a,b,d))/den if den else 0
   samples.append(dict(y=yy,rgb=a,borderless=b,coverage=v))
  rows.append(dict(peak=max(samples,key=lambda x:x['coverage'])['y'],samples=samples))
 Path(path+'.coverage.json').write_text(json.dumps(dict(rule=rule,scale=s,theme=theme,rows=rows),indent=2));return normal
QQuickWindow.grabWindow=grab
import main
raise SystemExit(main.run(True))
