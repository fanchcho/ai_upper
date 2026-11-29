# 中文维护说明：实现 body-row-experiment 对应的产品渲染或验证职责；边界见下方模块说明。
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path('app/src').resolve()))
from utils.qt_compat import QtGui
from markdown.document import render_markdown,BodyStyle,_Renderer
app=QtGui.QGuiApplication([]);original=QtGui.QTextBlockFormat.setLineHeight
out=[]
for line in [21.45,33.45,34.0,34.4375,34.45,34.9,35.0]:
 for padding in [0,6]:
  for borders in [1,0]:
   def height(self,h,t):return original(self,line if abs(h-34.45)<.01 else h,t)
   QtGui.QTextBlockFormat.setLineHeight=height
   d=QtGui.QTextDocument();d.setTextWidth(696);render_markdown(d,'Before\n\n| A | B |\n| --- | --- |\n| one | two |\n| three | four |\n\nAfter',BodyStyle(),696)
   table=d.rootFrame().childFrames()[0]
   if padding or not borders:
    for row in range(table.rows()):
     for col in range(table.columns()):
      cell=table.cellAt(row,col);f=cell.format().toTableCellFormat();f.setTopPadding(padding);f.setBottomPadding(padding);f.setBorder(borders);f.setLeftBorder(borders);f.setRightBorder(borders);f.setTopBorder(borders);f.setBottomBorder(borders);cell.setFormat(f)
   if not borders:
    tf=QtGui.QTextTableFormat(table.format());tf.setBorder(0);table.setFormat(tf)
   d.size();l=d.documentLayout();starts=[l.blockBoundingRect(table.cellAt(i,0).firstCursorPosition().block()).y() for i in range(table.rows())]
   out.append({'qt_border':borders,'requested_line':line,'cell_padding':padding,'row_y':starts,'advances':[b-a for a,b in zip(starts,starts[1:])],'before_y':l.blockBoundingRect(d.begin()).y(),'after_y':l.blockBoundingRect(d.lastBlock()).y(),'table_top_margin':table.format().topMargin(),'table_bottom_margin':table.format().bottomMargin()})
QtGui.QTextBlockFormat.setLineHeight=original
print(json.dumps(out,indent=2))
