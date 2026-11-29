# 中文维护说明：实现 geometry-probe 对应的产品渲染或验证职责；边界见下方模块说明。
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path('app/src').resolve()))
from utils.qt_compat import QtGui
from markdown.document import render_markdown,BodyStyle,_Renderer
app=QtGui.QGuiApplication([])
def measure(md):
 d=QtGui.QTextDocument();d.setTextWidth(696);render_markdown(d,md,BodyStyle(),content_width=696);d.size();l=d.documentLayout()
 def visit(f):
  out=[]
  for c in f.childFrames():
   r=l.frameBoundingRect(c);row={'kind':type(c).__name__,'rect':[r.x(),r.y(),r.width(),r.height()],'margin':[c.frameFormat().topMargin(),c.frameFormat().bottomMargin()]}
   if isinstance(c,QtGui.QTextTable):row['rows']=[l.blockBoundingRect(c.cellAt(i,0).firstCursorPosition().block()).y() for i in range(c.rows())]
   row['children']=visit(c);out.append(row)
  return out
 b=d.begin();blocks=[]
 while b.isValid():
  r=l.blockBoundingRect(b);f=b.blockFormat();blocks.append({'t':b.text(),'rect':[r.x(),r.y(),r.width(),r.height()],'margin':[f.topMargin(),f.bottomMargin()],'lh':f.lineHeight()});b=b.next()
 return {'frames':visit(d.rootFrame()),'blocks':blocks}
mds={'quote':'Before\n\n> Outer\n>\n> > Inner\n\n---\n\nAfter','p':'Before\n\n---\n\nAfter','table':'Before\n\n| A | B |\n| --- | --- |\n| one | two |\n| three | four |\n\nAfter'}
out={'before':{k:measure(v) for k,v in mds.items()}}
old=_Renderer._hairline
# actual layout spacer uses a transparent frame; rule gets its own child frame.
def rule(self,cursor,gap_before=0,gap_after=0,inside_frame=False):
 f=QtGui.QTextFrameFormat();f.setBorder(0);f.setPadding(0);f.setMargin(0);f.setTopMargin(max(gap_before,self._pending_top));f.setBottomMargin(gap_after)
 f.setHeight(QtGui.QTextLength(QtGui.QTextLength.FixedLength,1))
 outer=cursor.insertFrame(f)
 # rule background on the child only excludes outer margins
 inner=QtGui.QTextFrameFormat();inner.setBorder(0);inner.setMargin(0);inner.setPadding(0);inner.setHeight(QtGui.QTextLength(QtGui.QTextLength.FixedLength,1));inner.setBackground(self.color(self.palette.border));cursor.insertFrame(inner)
 cursor.setPosition(outer.lastPosition()+1);self._pending_top=0;self._has_content=False
_Renderer._hairline=rule
out['nested_rule']={k:measure(v) for k,v in mds.items()}
def spaced(self,cursor,gap_before=0,gap_after=0,inside_frame=False):
 previous=cursor.blockFormat().bottomMargin() if self._has_content else 0
 gap=max(gap_before,self._pending_top,previous) if cursor.position() else 0
 if gap:
  if self._has_content:
   f=cursor.blockFormat();f.setBottomMargin(0);cursor.setBlockFormat(f);cursor.insertBlock()
  f=QtGui.QTextBlockFormat();f.setLineHeight(gap,QtGui.QTextBlockFormat.FixedHeight.value);cursor.setBlockFormat(f)
  cf=QtGui.QTextCharFormat();cf.setFont(self.font(1));cf.setForeground(QtGui.QColor(0,0,0,0));cursor.insertText(chr(0x200b),cf)
 f=QtGui.QTextFrameFormat();f.setMargin(0);f.setBorder(0);f.setPadding(0);f.setHeight(QtGui.QTextLength(QtGui.QTextLength.FixedLength,1));f.setBackground(self.color(self.palette.border));fr=cursor.insertFrame(f)
 cursor.setPosition(fr.lastPosition()+1)
 if gap_after:
  f=QtGui.QTextBlockFormat();f.setLineHeight(gap_after,QtGui.QTextBlockFormat.FixedHeight.value);cursor.setBlockFormat(f)
  cf=QtGui.QTextCharFormat();cf.setFont(self.font(1));cf.setForeground(QtGui.QColor(0,0,0,0));cursor.insertText(chr(0x200b),cf)
 self._pending_top=0;self._has_content=bool(gap_after)
_Renderer._hairline=spaced
out['spacer_rule']={k:measure(v) for k,v in mds.items()}
_Renderer._hairline=old
# Table margin experiments include all formats, no visual coordinate correction.
oldtable=_Renderer._table
def table(self,cursor,block):
 previous=cursor.blockFormat().bottomMargin()
 oldtable(self,cursor,block)
 t=self.doc.rootFrame().childFrames()[-1];f=QtGui.QTextTableFormat(t.format());f.setTopMargin(previous);t.setFormat(f)
_Renderer._table=table
out['table_margin']=measure(mds['table'])
print(json.dumps(out,indent=2))
