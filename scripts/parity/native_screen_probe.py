# 中文维护说明：模块职责 — native_screen_probe
import sys
from PySide6.QtGui import QGuiApplication
a=QGuiApplication([]);assert a.primaryScreen().grabWindow(0).save(sys.argv[1])
