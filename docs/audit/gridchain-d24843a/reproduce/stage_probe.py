# 中文维护说明：实现 stage_probe 对应的产品渲染或验证职责；边界见下方模块说明。
import sys,os,json
from pathlib import Path
sys.path.insert(0,str(Path('app/src').resolve()))
from markdown.viewport import TableGridOverlay
from utils.qt_compat import QtCore,QtGui
paint=TableGridOverlay.paint

def matrix(m):return [m.m11(),m.m12(),m.m13(),m.m21(),m.m22(),m.m23(),m.m31(),m.m32(),m.m33()]
def point(p):return [p.x(),p.y()]
def traced(self,p):
 before=matrix(p.deviceTransform());paint(self,p)
 chain=[];item=self._surface
 while item:
  chain.append({'class':item.metaObject().className(),'name':item.objectName(),'position':point(item.position()),'scene':point(item.mapToScene(QtCore.QPointF())),'size':[item.width(),item.height()]});item=item.parentItem()
 device=p.device();path=os.environ['AI_UPPER_QML_SHOT'];data={'device_type':type(device).__name__,'device_dpr':device.devicePixelRatioF(),'window_dpr':self.window().devicePixelRatio(),'device_size':[device.width(),device.height()],'before_matrix':before,'after_matrix':matrix(p.deviceTransform()),'rows':self._row_lines,'columns':self._col_lines,'chain':chain}
 if isinstance(device,QtGui.QImage):
  im=device.copy();im.save(path+'.surface.png');x=round(im.width()/2);data['surface_rgba']=[[y,list(im.pixelColor(x,y).getRgb())] for y in range(im.height())]
 else:data['surface_readback']='unavailable: paint device is not QImage'
 Path(path+'.stages.json').write_text(json.dumps(data,indent=2))
TableGridOverlay.paint=traced
exec(Path('.tmp/gridchain-d24843a/grid_probe.py').read_text())
