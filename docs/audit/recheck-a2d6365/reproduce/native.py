from PySide6.QtGui import QGuiApplication
from PySide6.QtTest import QTest
app=QGuiApplication([]);QTest.qWait(500)
im=app.primaryScreen().grabWindow(0);print(im.size());print(im.save('docs/audit/recheck-a2d6365/electron-native-screen-a2d6365.png'))
