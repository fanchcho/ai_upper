# 中文维护说明：实现 fractional-font 对应的产品渲染或验证职责；边界见下方模块说明。
from PySide6.QtGui import QGuiApplication,QFont,QFontMetricsF,QRawFont
app=QGuiApplication([])
for hint in QFont.HintingPreference:
 for px in [11,11.44,11.5,12,12.32]:
  font=QFont('DejaVu Sans Mono');font.setHintingPreference(hint);font.setPointSizeF(px*72/96)
  m=QFontMetricsF(font);raw=QRawFont.fromFont(font);raw.setPixelSize(px)
  print(hint,px,'QFont',font.pixelSize(),m.ascent(),m.horizontalAdvance('README.md'),'QRawFont',raw.pixelSize(),sum(a.x() for a in raw.advancesForGlyphIndexes(raw.glyphIndexesForString('README.md'))),raw.ascent())
