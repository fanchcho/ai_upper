# 中文维护说明：实现 cell-padding 对应的产品渲染或验证职责；边界见下方模块说明。
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path('app/src').resolve()))
from utils.qt_compat import QtGui
from markdown.document import render_markdown,BodyStyle
app=QtGui.QGuiApplication([]);out=[]
for pad in [6,6.5,7]:
 d=QtGui.QTextDocument();d.setTextWidth(696);render_markdown(d,'| A | B |\n| --- | --- |\n| `README.md` | two |\n| three | four |',BodyStyle(),696);t=d.rootFrame().childFrames()[0];tf=QtGui.QTextTableFormat(t.format());tf.setBorder(0);t.setFormat(tf)
 for row in range(t.rows()):
  for col in range(t.columns()):
   cell=t.cellAt(row,col);f=cell.format().toTableCellFormat();f.setBorder(0);f.setLeftBorder(0);f.setRightBorder(0);f.setTopBorder(0);f.setBottomBorder(0);f.setTopPadding(pad);f.setBottomPadding(pad);f.setLeftPadding(10.5);f.setRightPadding(10.5);cell.setFormat(f)
   c=cell.firstCursorPosition();f=c.blockFormat();f.setLineHeight(21.45,QtGui.QTextBlockFormat.FixedHeight.value);f.setRightMargin(0);c.setBlockFormat(f);c.setPosition(c.position()+4,QtGui.QTextCursor.KeepAnchor);c.removeSelectedText()
 d.size();l=d.documentLayout();rows=[]
 for r in range(t.rows()):
  b=t.cellAt(r,0).firstCursorPosition().block();rect=l.blockBoundingRect(b);line=b.layout().lineAt(0);rows.append({'rect':[rect.x(),rect.y(),rect.width(),rect.height()],'baseline':rect.y()+line.y()+line.ascent()})
 out.append({'padding':pad,'rows':rows,'frame':str(l.frameBoundingRect(t))})
print(json.dumps(out,indent=2))
