# 中文维护说明：实现 table_selection 对应的产品渲染或验证职责；边界见下方模块说明。
"""Cell-based drag selection shared by tab rows and independently wrapped cells."""
from bisect import bisect_right
from utils.qt_compat import QtCore, QtGui, QtQuick


class _Highlight(QtQuick.QQuickPaintedItem):
    def __init__(self, owner):
        super().__init__(owner.parentItem())
        self.owner = owner
        self.setPosition(owner.position())
        self.setSize(owner.size())
        self.setZ(-.5)
        self.setAcceptedMouseButtons(QtCore.Qt.NoButton)
        self.setParent(owner)

    def paint(self, painter):
        color = self.owner.parentItem().property('selectionColor')
        for row, column in self.owner.selectedCells:
            painter.fillRect(self.owner.cellRect(row, column), color)


class TableSelection(QtQuick.QQuickItem):
    selectionChanged = QtCore.Signal()

    def __init__(self, parent, rect, widths, heights, texts, documents=None, scale=1):
        super().__init__(parent)
        self.setObjectName('tableSelection')
        self.setPosition(rect.topLeft()); self.setSize(rect.size())
        self.setZ(2)
        self.setAcceptedMouseButtons(QtCore.Qt.LeftButton)
        self._columns = [0.0]
        self._rows = [0.0]
        for width in widths:
            self._columns.append(self._columns[-1] + width)
        for height in heights:
            self._rows.append(self._rows[-1] + height)
        self._texts = texts
        self._documents = documents
        self._scale = scale
        self._anchor = self._end = None
        self._highlight = _Highlight(self)

    @QtCore.Property(str, notify=selectionChanged)
    def selectedText(self):
        if self._anchor is None:
            return ''
        r0, r1 = sorted((self._anchor[0], self._end[0]))
        c0, c1 = sorted((self._anchor[1], self._end[1]))
        return '\n'.join('\t'.join(row[c0:c1+1]) for row in self._texts[r0:r1+1])

    @QtCore.Property(list, notify=selectionChanged)
    def selectedCells(self):
        if self._anchor is None:
            return []
        r0, r1 = sorted((self._anchor[0], self._end[0]))
        c0, c1 = sorted((self._anchor[1], self._end[1]))
        return [[r, c] for r in range(r0, r1+1) for c in range(c0, c1+1)]

    def cellRect(self, row, column):
        return QtCore.QRectF(self._columns[column], self._rows[row],
                             self._columns[column+1]-self._columns[column],
                             self._rows[row+1]-self._rows[row])

    def _cell_at(self, point):
        return (max(0, min(len(self._rows)-2, bisect_right(self._rows, point.y())-1)),
                max(0, min(len(self._columns)-2, bisect_right(self._columns, point.x())-1)))

    def mousePressEvent(self, event):
        previous = self.parentItem().property('tableSelection')
        if previous is not None and previous is not self:
            previous.deselect()
        self.parentItem().deselect()
        self.parentItem().setProperty('tableSelection', self)
        self._anchor = self._end = self._cell_at(event.position())
        self._press_position = event.position()
        row, column = self._anchor
        if self._documents is None:
            doc = self.parentItem().property('textDocument').textDocument()
            point = self.position() + event.position()
        else:
            doc = self._documents[row][column]
            rect = self.cellRect(row, column)
            point = event.position() - rect.topLeft() - QtCore.QPointF(
                11*self._scale, (rect.height()-doc.size().height())/2)
        self._link = doc.documentLayout().anchorAt(point)
        self.forceActiveFocus()
        self.setKeepMouseGrab(True)
        self.selectionChanged.emit(); self._highlight.update()
        event.accept()

    def mouseMoveEvent(self, event):
        self._end = self._cell_at(event.position())
        self.selectionChanged.emit(); self._highlight.update()
        event.accept()

    def mouseReleaseEvent(self, event):
        self.mouseMoveEvent(event)
        self.setKeepMouseGrab(False)
        if (self._link and self._anchor == self._end
                and (event.position()-self._press_position).manhattanLength()
                < QtGui.QGuiApplication.styleHints().startDragDistance()):
            self.deselect()
            QtCore.QMetaObject.invokeMethod(self.parentItem(), 'linkActivated',
                                           QtCore.Qt.DirectConnection,
                                           QtCore.Q_ARG(str, self._link))

    def keyPressEvent(self, event):
        if event.matches(QtGui.QKeySequence.Copy):
            self.copy(); event.accept()
        else:
            event.ignore()

    @QtCore.Slot()
    def copy(self):
        QtGui.QGuiApplication.clipboard().setText(self.selectedText)

    @QtCore.Slot()
    def selectAll(self):
        self._anchor = (0, 0)
        self._end = (len(self._texts)-1, len(self._texts[0])-1)
        self.selectionChanged.emit(); self._highlight.update()

    @QtCore.Slot()
    def deselect(self):
        self._anchor = self._end = None
        self.selectionChanged.emit(); self._highlight.update()

    def dispose(self):
        if self.parentItem().property('tableSelection') is self:
            self.parentItem().setProperty('tableSelection', None)
        self._highlight.setParentItem(None)
        self.setParentItem(None)
        self.deleteLater()
