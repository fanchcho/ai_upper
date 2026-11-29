# 中文维护说明：实现 layout_paths 对应的产品渲染或验证职责；边界见下方模块说明。
import json
from pathlib import Path
from PySide6.QtCore import QObject,QSizeF,Slot
from PySide6.QtGui import QGuiApplication,QTextDocument,QTextCursor,QTextCharFormat,QTextFormat,QTextObjectInterface,QTextBlockFormat,QPyTextObject
app=QGuiApplication([]);rows=[]
class Obj(QPyTextObject):
 def intrinsicSize(self,doc,pos,fmt):return QSizeF(100,34.4375)
 def drawObject(self,*args):pass
for mode in ['table','object','object_fixed','paragraph']:
 for height in [34,34.4375,34.45]:
  d=QTextDocument();d.setDocumentMargin(0);c=QTextCursor(d)
  if mode=='table':
   t=c.insertTable(3,1)
   for i in range(3):
    cc=t.cellAt(i,0).firstCursorPosition();b=QTextBlockFormat();b.setLineHeight(height,QTextBlockFormat.FixedHeight.value);cc.setBlockFormat(b);cc.insertText('sample')
  elif mode.startswith('object'):
   o=Obj();d.documentLayout().registerHandler(QTextFormat.UserObject+1,o);f=QTextCharFormat();f.setObjectType(QTextFormat.UserObject+1)
   for i in range(3):
    if mode=='object_fixed':
     b=QTextBlockFormat();b.setLineHeight(height,QTextBlockFormat.FixedHeight.value);c.setBlockFormat(b)
    c.insertText('\ufffc',f);c.insertBlock()
  else:
   for i in range(3):
    b=QTextBlockFormat();b.setLineHeight(height,QTextBlockFormat.FixedHeight.value);c.setBlockFormat(b);c.insertText('sample');c.insertBlock()
  d.setTextWidth(300);d.size();b=d.begin();rs=[]
  while b.isValid():
   r=d.documentLayout().blockBoundingRect(b);rs.append({'text':b.text(),'y':r.y(),'h':r.height(),'baseline':r.y()+b.layout().lineAt(0).ascent() if b.layout().lineCount() else None});b=b.next()
  rows.append({'mode':mode,'requested_height':height,'document_height':d.size().height(),'blocks':rs})
Path('docs/audit/four-49051cf/layout-paths.json').write_text(json.dumps(rows,indent=2));print(json.dumps(rows,indent=2))
