# 中文维护说明：实现 qml-detail-retry 对应的产品渲染或验证职责；边界见下方模块说明。
import sys,os
from pathlib import Path
sys.path.insert(0,str(Path('app/src').resolve()))
from PySide6.QtCore import QTimer,QPoint,Qt
from PySide6.QtTest import QTest
import qml_shell
select_page_original=qml_shell._select_page
mode=sys.argv[1]
def select(w):
 select_page_original(w)
 def click():
  def walk(o):
   yield o
   for c in o.childItems():yield from walk(c)
  alpha=next((o for o in walk(w.contentItem()) if o.property('visible') and o.property('text')=='alpha'),None)
  if alpha is None:
   QTimer.singleShot(30,click);return
  p=alpha.mapToScene(alpha.boundingRect().center());QTest.mouseClick(w,Qt.LeftButton,Qt.NoModifier,QPoint(round(p.x()),round(p.y())))
  if mode=='roles-popup':
   def roles():
    t=next(o for o in walk(w.contentItem()) if o.objectName()=='extensionRolesTrigger');p=t.mapToScene(t.boundingRect().center());QTest.mouseClick(w,Qt.LeftButton,Qt.NoModifier,QPoint(round(p.x()),round(p.y())))
   QTimer.singleShot(100,roles)
 QTimer.singleShot(0,click)
qml_shell._select_page=select
from PySide6.QtQuick import QQuickWindow
from PySide6.QtCore import QObject
original_grab = QQuickWindow.grabWindow
def checked_grab(w):
    if mode == 'roles-popup':
        assert any(o.property('opened') for o in w.findChildren(QObject, 'extensionRolesPopup')), 'popup must be open before capture'
        print('POPUP VERIFIED OPEN', flush=True)
    return original_grab(w)
QQuickWindow.grabWindow = checked_grab
exec(Path('.tmp/close-b2b1844e6d/inspect-main.py').read_text())
