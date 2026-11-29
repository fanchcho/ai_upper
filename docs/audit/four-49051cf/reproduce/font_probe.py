# 中文维护说明：实现 font_probe 对应的产品渲染或验证职责；边界见下方模块说明。
from PySide6.QtGui import QGuiApplication,QFont,QFontMetricsF,QRawFont,QTextLayout
from pathlib import Path
import json
app=QGuiApplication([]);rows=[]
for hint in [QFont.PreferDefaultHinting,QFont.PreferNoHinting,QFont.PreferVerticalHinting,QFont.PreferFullHinting]:
 f=QFont('Courier New');f.setPointSizeF(11.44*72/96);f.setHintingPreference(hint)
 raw=QRawFont.fromFont(f);raw.setPixelSize(11.44)
 rows.append({'hint':str(hint),'font':raw.familyName(),'metrics':QFontMetricsF(f).horizontalAdvance('README.md'),'raw':sum(p.x() for p in raw.advancesForGlyphIndexes(raw.glyphIndexesForString('README.md'))),'rawAscent':raw.ascent()})
print(json.dumps(rows,indent=2));Path('docs/audit/four-49051cf/font-probe.json').write_text(json.dumps(rows,indent=2))
