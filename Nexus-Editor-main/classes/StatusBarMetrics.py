from PyQt5.QtWidgets import *
from PyQt5.QtCore import QRect, Qt, QSize, pyqtSlot
from PyQt5.QtGui import QColor, QPainter, QPaintEvent

class StatusBarMetrics(QWidget):
    def __init__(self, editor: QPlainTextEdit):
        QWidget.__init__(self, parent=editor)
        self.editor = editor
        self.status_bar = QStatusBar(self)
        #labels for the status bar in code editor 
        #add the status at the bottom of the editor 
        self.status_bar.setStyleSheet("QStatusBar{background:rgb(64, 66, 68);color:rgb(220, 220, 220);padding:5px;border:0;}")
        self.line = QLabel()
        self.charCount = QLabel()
        self.Type = QLabel()
        #add the widget align this at the bottom and remove the line between widget
        # self.status_bar.addWidget(self.line)
        # self.status_bar.addWidget(self.charCount)
        # self.status_bar.addWidget(self.Type)
        #connecting signals to slots
        # self.editor.cursorPositionChanged.connect(self.updateStatusBar)
        # self.editor.textChanged.connect(self.updateStatusBar)
        # self.editor.selectionChanged.connect(self.updateStatusBar)
        # self.editor.blockCountChanged.connect(self.updateStatusBar)
        # self.editor.updateRequest.connect(self.updateStatusBar)
        self.fontMetrics = editor
        #self.editor.updateRequest.connect(Update)
    #create the update status bar function for updating the labels
    def paintEvent(self, event: QPaintEvent):
        painter = QPainter(self)
        painter.fillRect(event.rect(), QColor(64, 66, 68))  # Background color
        text = f"Line: {self.editor.textCursor().blockNumber() + 1}, Column: {self.editor.textCursor().columnNumber()}"
        painter.setPen(QColor(220, 220, 220))  # Text color
        painter.drawText(self.rect(), Qt.AlignBottom | Qt.AlignVCenter, text)
    #write the update event according to the paint event above
    #def updateStatusBar(self):

    def sizeHint(self):
        return QSize(self.editor.viewport().width(), 220)
    def currentSelection(self):
        return self.editor.textCursor().selectedText()
        #return the current selection
    def currentBlockCount(self):
        return self.editor.blockCount()
        #return the current block count
    def currentBlock(self):
        return self.editor.textCursor().block()
        #return the current block
    def currentCharFormat(self):
        return self.editor.textCursor().charFormat()
        #return the current char format
    


