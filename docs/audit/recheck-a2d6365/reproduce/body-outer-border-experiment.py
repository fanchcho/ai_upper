# 中文维护说明：实现 body-outer-border-experiment 对应的产品渲染或验证职责；边界见下方模块说明。
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path('app/src').resolve()))
from utils.qt_compat import QtGui,QtQuick
from markdown.document import render_markdown,BodyStyle
from markdown.inline import prepare_inline_boxes
from markdown.viewport import attach_table_grids
app=QtGui.QGuiApplication([])
out=[]
for height in [0,.5,1]:
 d=QtGui.QTextDocument();d.setTextWidth(696);render_markdown(d,'Before\n\n| A | B |\n| --- | --- |\n| `README.md` | two |\n| three | four |\n\nAfter',BodyStyle(),696)
 parent=QtQuick.QQuickItem();parent.setWidth(696)
 class Quick:
  def parent(self):return parent
 prepare_inline_boxes(d);grids=attach_table_grids(Quick(),d,QtGui.QColor('#e6e6ea'))
 table=d.rootFrame().childFrames()[0];tf=QtGui.QTextTableFormat(table.format());tf.setBottomMargin(12);table.setFormat(tf)
 for row in [0,table.rows()-1]:
  for col in range(table.columns()):
   cell=table.cellAt(row,col);cf=cell.format().toTableCellFormat()
   if row==0:cf.setTopPadding(cf.topPadding()+height)
   else:cf.setBottomPadding(cf.bottomPadding()+height)
   cell.setFormat(cf)
 d.size();l=d.documentLayout();g=grids[0]
 out.append({'margin_bottom':height,'constraints':[v.rawValue() for v in tf.columnWidthConstraints()],'specified_width':tf.width().rawValue(),'grid_rect':[g.x(),g.y(),g.width(),g.height()],'row_lines':g._row_lines,'columns':g._col_lines,'first':str(l.blockBoundingRect(table.cellAt(0,0).firstCursorPosition().block())),'last':str(l.blockBoundingRect(table.cellAt(2,0).firstCursorPosition().block())),'after_y':l.blockBoundingRect(d.lastBlock()).y(),'cells':[{'top':table.cellAt(0,c).format().toTableCellFormat().topPadding(),'bottom':table.cellAt(0,c).format().toTableCellFormat().bottomPadding(),'line':table.cellAt(0,c).firstCursorPosition().blockFormat().lineHeight()} for c in range(2)]})
print(json.dumps(out,indent=2))
