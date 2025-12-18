from PyQt5.QtWidgets import *
from PyQt5.QtCore import QRect, Qt, QSize, pyqtSlot
from PyQt5.QtGui import QColor, QPainter, QPaintEvent

class LineNumberArea(QWidget):
    def __init__(self, editor: QPlainTextEdit, spacing=5):
        QWidget.__init__(self, parent=editor)
        self.editor = editor
        self.spacing = spacing
        self.updateWidth(0)
        self.editor.blockCountChanged.connect(self.updateWidth)
        self.editor.updateRequest.connect(self.update)

    def sizeHint(self):
        return QSize(self.areaWidth(), 0)

    def paintEvent(self, event: QPaintEvent):
        editor = self.editor
        painter = QPainter(self)
        painter.fillRect(event.rect(), QColor(64, 66, 68))
        block = editor.firstVisibleBlock()
        blockNumber = block.blockNumber()
        top = editor.blockBoundingGeometry(block).translated(editor.contentOffset()).top()
        bottom = top + editor.blockBoundingRect(block).height()
        while block.isValid() and top <= event.rect().bottom():
            if block.isVisible() and bottom >= event.rect().top():
                number = str(blockNumber + 1)
                painter.setPen(QColor(220, 220, 220))
                painter.drawText(0, int(top), self.width() - self.spacing,
                                 editor.fontMetrics().height(),
                                 Qt.AlignRight, number)
            block = block.next()
            top = bottom
            bottom = top + editor.blockBoundingRect(block).height()
            blockNumber += 1

    def resize(self):
        rect = self.editor.contentsRect()
        self.setGeometry(QRect(rect.left(), rect.top(), self.areaWidth(), rect.height()))

    def areaWidth(self):
        digits = len(str(self.editor.blockCount()))
        space = self.editor.fontMetrics().width('9')*digits + self.spacing*2
        return space
    
    def update(self, rect :QRect, dy :int):
        if dy:
            self.scroll(0, dy)
        else:
            super().update(0, rect.y(), self.width(), rect.height())
        if rect.contains(self.editor.viewport().rect()):
            self.updateWidth(0)

    def updateWidth(self, _):
        self.editor.setViewportMargins(self.areaWidth(), 0, 0, 0)
