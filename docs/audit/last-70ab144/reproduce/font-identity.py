# 中文维护说明：实现 font-identity 对应的产品渲染或验证职责；边界见下方模块说明。
from PySide6.QtGui import QGuiApplication,QFont,QTextLayout
import json
app=QGuiApplication([]);f=QFont();f.setFamilies(['DejaVu Sans','Noto Sans CJK SC']);f.setPixelSize(14);layout=QTextLayout('Hg中文',f);layout.beginLayout();line=layout.createLine();line.setLineWidth(150);layout.endLayout();print(json.dumps([{'font':r.rawFont().familyName(),'glyphs':list(r.glyphIndexes()),'positions':[[p.x(),p.y()] for p in r.positions()],'ascent':r.rawFont().ascent(),'descent':r.rawFont().descent()} for r in layout.glyphRuns()],indent=2))
