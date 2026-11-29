# 中文维护说明：实现 composite 对应的产品渲染或验证职责；边界见下方模块说明。
import base64,math,re,xml.etree.ElementTree as ET
from PySide6.QtCore import QRectF,QBuffer,QIODevice
from PySide6.QtGui import QImage,QPainter
from PySide6.QtSvg import QSvgRenderer
SVG='{http://www.w3.org/2000/svg}'
def compose(svg,size):
 root=ET.fromstring(svg);view=[float(v) for v in root.get('viewBox').split()];scale=size/view[2]
 defs=root.find(SVG+'defs');clips={e.get('id'):e for e in defs} if defs is not None else {}
 visible=[e for e in root if e.tag!=SVG+'defs']
 # Bounds include overflow; masking will remove paint outside the original clip paths.
 def bounds_for(elements):
  group=ET.Element(SVG+'g',{'id':'paint-bounds'})
  for e in elements:group.append(e)
  bounds_root=ET.Element(root.tag,root.attrib);bounds_root.append(group)
  return QSvgRenderer(ET.tostring(bounds_root)).boundsOnElement('paint-bounds')
 bounds=QRectF(*view)
 for e in visible:
  rect=bounds_for([e]);clip=e.get('clip-path')
  if clip:rect=rect.intersected(bounds_for(list(clips[clip[5:-1]])))
  bounds=bounds.united(rect)
 x=math.floor((bounds.x()-view[0])*scale);y=math.floor((bounds.y()-view[1])*scale)
 right=math.ceil((bounds.right()-view[0])*scale);bottom=math.ceil((bounds.bottom()-view[1])*scale)
 canvas=QRectF(view[0]+x/scale,view[1]+y/scale,(right-x)/scale,(bottom-y)/scale)
 def raster(elements):
  r=ET.Element(root.tag,{'viewBox':' '.join(map(str,[canvas.x(),canvas.y(),canvas.width(),canvas.height()]))})
  for e in elements:r.append(e)
  image=QImage(right-x,bottom-y,QImage.Format_ARGB32_Premultiplied);image.fill(0)
  p=QPainter(image);QSvgRenderer(ET.tostring(r)).render(p,QRectF(0,0,image.width(),image.height()));p.end();return image
 image=QImage(right-x,bottom-y,QImage.Format_ARGB32_Premultiplied);image.fill(0);p=QPainter(image)
 for e in visible:
  layer=raster([e]);clip=e.get('clip-path')
  if clip:
   mask=raster(list(clips[clip[5:-1]]));q=QPainter(layer);q.setCompositionMode(QPainter.CompositionMode_DestinationIn);q.drawImage(0,0,mask);q.end()
  p.drawImage(0,0,layer)
 p.end();return image,[x,y,right-x,bottom-y]
if __name__=='__main__':
 from pathlib import Path
 from PySide6.QtGui import QGuiApplication
 a=QGuiApplication([]);O=Path('docs/audit/avatar-8e3ea9f')
 for f in O.glob('qml-8e3ea9f20d-dark-quick-seven-*.svg'):
  im,rect=compose(f.read_text(),48);im.save(str(f.with_suffix('.composed.png')));print(f.stem,rect)
