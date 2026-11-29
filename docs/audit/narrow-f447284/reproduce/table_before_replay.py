# 中文维护说明：实现 table_before_replay 对应的产品渲染或验证职责；边界见下方模块说明。
import sys,json,os,subprocess
from pathlib import Path
sys.path[:0]=[str(Path('app/src').resolve()),str(Path('app/tests').resolve())]
import pytest
from qml_shell_sessions import transcript_markdown
from mvvm.models.chat_models import Message
from PySide6.QtGui import QGuiApplication,QTextTable
from PySide6.QtCore import QCoreApplication,QEvent,QPointF,Qt
from test_qml_context_menu import _build_window,_find_item,_pump
from PySide6.QtTest import QTest
import markdown.document as dm
import markdown.table_rows as tr
exec(compile(subprocess.check_output(['git','show','f447284:app/src/markdown/document.py']),'<before-document>','exec'),dm.__dict__)
exec(compile(subprocess.check_output(['git','show','f447284:app/src/markdown/table_rows.py']),'<before-table-rows>','exec'),tr.__dict__)
before=False
if before:
 import markdown.table_rows as module
 exec(compile(subprocess.check_output(['git','show','fc669d8:app/src/markdown/table_rows.py']),'<baseline-table_rows>','exec'),module.__dict__)
if before:
 baseline_attach=module.attach_row_grids
 module.attach_row_grids=lambda q,d,c,style:baseline_attach(q,d,c)
def iter_blocks(d):
 b=d.begin()
 while b.isValid():
  yield b
  b=b.next()
app=QGuiApplication([]);O=Path('docs/audit/narrow-f447284');rows=[];stage='before-replay';head=subprocess.check_output(['git','rev-parse','--short=10','HEAD'],text=True).strip();scale=os.environ.get('QT_SCALE_FACTOR','1')
for theme in ['dark','light']:
 for width in [600,90,110]:
  m=pytest.MonkeyPatch();base=Path('/tmp/ai-upper-grid/.tmp')/f'{stage}-{scale}-{theme}-{width}';base.mkdir(parents=True,exist_ok=True)
  import shutil
  shutil.rmtree(base/'home',ignore_errors=True)
  w,b,store,home,ticker,engine=_build_window(base,m)
  try:
   w.setProperty('page','chat');b._settings.set_config({'theme':theme});b._apply_theme();v=_find_item(w.contentItem(),'bodyView');v.setWidth(width);b._body.set_width(width);b._body.set_markdown(transcript_markdown([Message(role='assistant',content='| A | B | C |\n| --- | --- | --- |\n| one | two | three |\n| four | five | six |')],lang='en'));doc=b._body.attach(v.property('textDocument'));_pump(app,.3)
   name=f'table-{stage}-{head}-dpi{scale}-{theme}-{width}';w.grabWindow().save(str(O/(name+'.png')))
   grid=b._body._grids[0];p=v.mapToScene(QPointF());a={'stage':stage,'theme':theme,'scale':scale,'width':width,'row_lines':grid._row_lines,'global_rows':[y+p.y() for y in grid._row_lines],'column_lines':grid._col_lines,'file':str((O/(name+'.png')).resolve())}
   selection=_find_item(w.contentItem(),'tableSelection')
   if selection:
    start=selection.mapToScene(selection.cellRect(1,1).center());end=selection.mapToScene(selection.cellRect(2,2).center())
   else:
    cursor1=doc.find('two').selectionStart();cursor2=doc.find('six').selectionEnd();r=v.positionToRectangle(cursor1);z=v.positionToRectangle(cursor2);start=v.mapToScene(QPointF(r.x(),r.y()+r.height()/2));end=v.mapToScene(QPointF(z.x(),z.y()+z.height()/2))
   QTest.mousePress(w,Qt.LeftButton,Qt.NoModifier,start.toPoint());QTest.mouseMove(w,end.toPoint(),100);QTest.mouseRelease(w,Qt.LeftButton,Qt.NoModifier,end.toPoint());_pump(app,.2)
   def tables(frame):
    for child in frame.childFrames():
     if isinstance(child,QTextTable) and child.columns()==3:yield child
     yield from tables(child)
   a['native_rows']=[[[doc.documentLayout().blockBoundingRect(t.cellAt(r,c).firstCursorPosition().block()).y(),t.cellAt(r,c).firstCursorPosition().block().text()] for c in range(t.columns())] for t in tables(doc.rootFrame()) for r in range(t.rows())]
   a['wraps']=[[[block.text()[block.layout().lineAt(i).textStart():block.layout().lineAt(i).textStart()+block.layout().lineAt(i).textLength()] for block in iter_blocks(cell) for i in range(block.layout().lineCount())] for cell in row] for row in doc._fractional_cells[0]]
   a['renderer_source']='fc669d864e table_rows replay' if before else head
   a['gesture']={'press':[start.x(),start.y()],'release':[end.x(),end.y()]};a['selectedText']=selection.selectedText if selection else v.property('selectedText');a['cells']=selection.selectedCells if selection else None;a['rects']=[[selection.cellRect(r,c).x(),selection.cellRect(r,c).y(),selection.cellRect(r,c).width(),selection.cellRect(r,c).height()] for r,c in selection.selectedCells] if selection else None
   w.grabWindow().save(str(O/(name+'-selection.png')));rows.append(a)
  finally:ticker.stop();w.close();engine.deleteLater();QCoreApplication.sendPostedEvents(None,QEvent.DeferredDelete);m.undo()
(O/f'table-{stage}-dpi{scale}.json').write_text(json.dumps(rows,indent=2));print(json.dumps(rows))
