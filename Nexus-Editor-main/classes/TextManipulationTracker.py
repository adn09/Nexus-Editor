from PyQt5.QtGui import *
from PyQt5.QtCore import *
from PyQt5.QtWidgets import *
from classes.datastructures.Stack import Stack
from classes.Operation import Operation,OperationType

class TextManipulationTracker():
    def __init__(self,editor :QPlainTextEdit,content:str) -> None:
        self.editor = editor
        self.undoStack = Stack()
        self.redoStack = Stack()
        self.currentLine = 0
        self.newLineAdded = False
        if content is not None:
            self.currentOpr = Operation(content, 0,len(str.split(content,'\n')),OperationType.line_modified)
        else:
            self.currentOpr = Operation("", 0,0,OperationType.line_modified)
        self.undoStack.push(self.currentOpr)
        self.currentOpr = None
        editor.textChanged.connect(self.textChangedHandler)

    def textChangedHandler(self):
        if self.currentOpr != None:
            self.undoStack.push(self.currentOpr)
            if not self.redoStack.isEmpty():
                self.redoStack.clear()
            self.currentOpr = None

        if self.newLineAdded:
            self.currentLine = self.editor.textCursor().blockNumber()
            self.newLineAdded = False

        elif self.currentLine != self.editor.textCursor().blockNumber() and not self.editor.document().isModified():
            self.addToUndoStack()
            self.currentLine = self.editor.textCursor().blockNumber()

    def addToUndoStack(self,oprType: OperationType):
        to = self.editor.textCursor().blockNumber()
        if oprType == OperationType.line_added:
            till = to + 1
        else:
            till = to
        text = self.editor.textCursor().block().text()
        self.currentOpr = Operation(text, to, till, oprType)
        self.undoStack.push(self.currentOpr)
        if not self.redoStack.isEmpty():
            self.redoStack.clear()
        self.currentOpr = None

    def undoLastOpr(self):
        editor = self.editor
        if self.undoStack.size()==1:
            editor.setPlainText(self.undoStack.seek().data.data)
            cursor = editor.textCursor()
            cursor.movePosition(QTextCursor.Start,QTextCursor.MoveAnchor)
            editor.setTextCursor(cursor)
            return
        else:
            opr = self.undoStack.pop()
        if self.redoStack.isEmpty():
            cursor = editor.textCursor()
            pos = cursor.blockNumber()
            self.redoStack.push(Operation(cursor.block().text(),pos,pos,OperationType.line_modified))
        opr = opr.data
        editor.moveCursor(QTextCursor.Start)
        cursor = QTextCursor(editor.document().findBlockByLineNumber(opr.till))
        to = cursor.blockNumber()
        if opr.opr == OperationType.line_deleted:
            text = cursor.selectedText()
            cursor.removeSelectedText()
            cursor.insertText('\n')
            cursor.movePosition(QTextCursor.PreviousCharacter,QTextCursor.MoveAnchor)
            to = cursor.blockNumber()
            till = to
            redoOpr = Operation(text,to,till,OperationType.line_added)
            self.redoStack.push(redoOpr)
            editor.setTextCursor(cursor)
            return
        if opr.to != opr.till:
            cursor.movePosition(QTextCursor.EndOfLine, QTextCursor.MoveAnchor)
            to = cursor.blockNumber()
            for i in range(opr.to,opr.till):
                cursor.movePosition(QTextCursor.Up, QTextCursor.KeepAnchor)
            cursor.movePosition(QTextCursor.StartOfLine, QTextCursor.KeepAnchor)
        else:
            cursor.movePosition(QTextCursor.EndOfLine, QTextCursor.KeepAnchor)
        text = cursor.selectedText()
        cursor.removeSelectedText()
        cursor.insertText(opr.data)
        till = cursor.blockNumber()
        redoOpr = Operation(text,to,till,OperationType.line_selection)
        self.redoStack.push(redoOpr)
        editor.setTextCursor(cursor)
    
    def redoLastOpr(self):
        editor = self.editor
        if self.redoStack.size()==1:
            return
        opr = self.redoStack.pop()
        opr = opr.data
        editor.moveCursor(QTextCursor.Start)
        cursor = QTextCursor(editor.document().findBlockByLineNumber(opr.till))
        to = cursor.blockNumber()
        if opr.to != opr.till:
            cursor.movePosition(QTextCursor.EndOfLine, QTextCursor.MoveAnchor)
            for i in range(opr.to,opr.till):
                cursor.movePosition(QTextCursor.Up, QTextCursor.KeepAnchor)
            cursor.movePosition(QTextCursor.StartOfLine, QTextCursor.KeepAnchor)
        else:
            cursor.movePosition(QTextCursor.EndOfLine, QTextCursor.KeepAnchor)
        text = cursor.selectedText()
        cursor.removeSelectedText()
        cursor.insertText(opr.data)
        till = cursor.blockNumber()
        opr2 = Operation(text,to,till,OperationType.line_selection)
        self.undoStack.push(opr2)
        editor.setTextCursor(cursor)
        

    def addSelectionBlock(self):
        cursor = self.editor.textCursor()
        start = cursor.selectionStart()
        end = cursor.selectionEnd()
        cursor.setPosition(start,QTextCursor.MoveAnchor)
        cursor.movePosition(QTextCursor.StartOfLine,QTextCursor.MoveAnchor)
        pos = cursor.blockNumber()
        cursor.setPosition(end,QTextCursor.KeepAnchor)
        cursor.movePosition(QTextCursor.EndOfLine,QTextCursor.KeepAnchor)
        self.currentOpr = Operation(cursor.selectedText(),pos,pos,OperationType.line_selection)

    def processEvents(self,event:QEvent):
        editor = self.editor
        if (event.type() == QEvent.KeyPress):
            key = event.key()
            if editor.textCursor().hasSelection() == True:
                self.addSelectionBlock()
                
            if (key == Qt.Key_Backspace and self.currentOpr==None):
                if self.undoStack.seek().data.to != editor.textCursor().blockNumber():
                    self.addToUndoStack(OperationType.line_modified)
                if self.undoStack.seek().data.to == editor.textCursor().blockNumber():
                    cursor = editor.textCursor()
                    cursorText = cursor.block().text()
                    lastOprData = self.undoStack.seek().data.data
                    if (len(cursorText)<1):
                        self.newLineAdded = True
                        self.addToUndoStack(OperationType.line_deleted)
                    if(len(lastOprData)>=1 and len(cursorText)>=1):
                        pred1 = str.isalnum(lastOprData[-1]) 
                        pred2 = str.isalnum(cursorText[-1])
                        if ((pred1 and not pred2) or (not pred1 and pred2)):
                            self.addToUndoStack(OperationType.line_modified)
            elif(key == Qt.Key_Return):
                self.newLineAdded = True
                self.addToUndoStack(OperationType.line_added)
            elif (key == Qt.Key_Space):
                self.addToUndoStack(OperationType.line_modified)

            if (event.modifiers() == Qt.ControlModifier and key == Qt.Key_Z):
                editor.blockSignals(True)
                self.undoLastOpr()
                editor.blockSignals(False)
                editor.repaint()
                return True
            elif (event.modifiers() == Qt.ControlModifier and key == Qt.Key_Y):
                editor.blockSignals(True)
                self.redoLastOpr()
                editor.blockSignals(False)
                editor.repaint()
                return True