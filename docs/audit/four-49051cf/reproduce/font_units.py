# 中文维护说明：实现 font_units 对应的产品渲染或验证职责；边界见下方模块说明。
import struct,json
from pathlib import Path
from PySide6.QtGui import QGuiApplication,QFont,QRawFont
app=QGuiApplication([]);f=QFont('DejaVu Sans Mono');f.setPointSizeF(11.44*72/96);r=QRawFont.fromFont(f);head=bytes(r.fontTable('head'));hhea=bytes(r.fontTable('hhea'));hmtx=bytes(r.fontTable('hmtx'));upem=struct.unpack_from('>H',head,18)[0];count=struct.unpack_from('>H',hhea,34)[0];rows=[]
for text,target in [('README.md',73.984375),('src/',39.546875),('package.json',94.640625)]:
 advances=[struct.unpack_from('>H',hmtx,min(g,count-1)*4)[0] for g in r.glyphIndexesForString(text)];advance=sum(advances)/upem*11.44;width=round(advance*64)/64+12;rows.append({'text':text,'unitsPerEm':upem,'advanceUnits':advances,'unrounded_width':advance+12,'css_fixed_width':width,'target':target,'delta':width-target})
Path('docs/audit/four-49051cf/font-units.json').write_text(json.dumps(rows,indent=2));print(rows)
