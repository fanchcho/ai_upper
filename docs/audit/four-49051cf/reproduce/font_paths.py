# 中文维护说明：实现 font_paths 对应的产品渲染或验证职责；边界见下方模块说明。
from pathlib import Path
import json
from PySide6.QtGui import QGuiApplication,QFont,QFontMetricsF,QRawFont,QTextLayout
app=QGuiApplication([]);rows=[]
for text,target in [('README.md',73.984375),('src/',39.546875),('package.json',94.640625)]:
 for path in ['default','design-metrics','raw-spacing']:
  f=QFont('DejaVu Sans Mono');f.setPointSizeF(11.44*72/96)
  raw=QRawFont.fromFont(f);raw.setPixelSize(11.44)
  if path=='raw-spacing':f.setLetterSpacing(QFont.AbsoluteSpacing,sum(p.x() for p in raw.advancesForGlyphIndexes(raw.glyphIndexesForString(text)))/len(text)-QFontMetricsF(f).horizontalAdvance(text)/len(text))
  l=QTextLayout(text,f);o=l.textOption();o.setUseDesignMetrics(path=='design-metrics');l.setTextOption(o);l.beginLayout();line=l.createLine();line.setLineWidth(1000);l.endLayout();width=line.naturalTextWidth()+12
  rows.append({'text':text,'path':path,'target':target,'width':width,'delta':width-target,'family':raw.familyName(),'ascent':line.ascent(),'descent':line.descent()})
Path('docs/audit/four-49051cf/font-paths.json').write_text(json.dumps(rows,indent=2));print(rows)
