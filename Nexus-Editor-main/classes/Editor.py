from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from classes.LineNumberArea import LineNumberArea
import classes.Lexers as lex
from classes.TextManipulationTracker import TextManipulationTracker
from classes.datastructures.CircularLinkList import CircularLinkList


class HighLightText():
    def __init__(self,pos :int,size :int) -> None:
        self.pos = pos
        self.size = size
class Editor(QPlainTextEdit):
    def __init__(self,content=None, parent=None, filePath = None):
        super(Editor,self).__init__(parent)
        QPlainTextEdit.setStyleSheet(self,"QPlainTextEdit{background:rgb(46, 47, 48);color:whitesmoke;padding:5px;border:0;}")
        self.lineNumberArea = LineNumberArea(self, 10)
        self.setLineWrapMode(QPlainTextEdit.NoWrap)
        self.cursorPositionChanged.connect(self.highlightCurrentLine)
        self.highlightCurrentLine()
        self.setFontSize(12)
        self.highlightedWords = CircularLinkList()
        self.currentFindIdx = -1
        self.filePath = filePath
        self.installEventFilter(self)
        if content is not None:
            self.setPlainText(content)
        self.historyTracker = TextManipulationTracker(self,content)


    def findAll(self,text :str,caseMode :bool):
        self.clearHighlighting()
        if len(text) < 1:
            return
        self.highlightedWords.resetCurrentItem()
        cursor = self.textCursor()
        format = QTextCharFormat()
        format.setBackground(QBrush(QColor(138, 127, 44)))
        regex = QRegExp(text)
        regex.setCaseSensitivity(caseMode)
        pos = 0
        index = regex.indexIn(self.toPlainText(), pos)
        while (index != -1):
            cursor.setPosition(index)
            cursor.setPosition(index+len(text),QTextCursor.KeepAnchor)
            self.highlightedWords.insertAtTail(HighLightText(index,len(text)))
            cursor.mergeCharFormat(format)
            pos = index + regex.matchedLength()
            index = regex.indexIn(self.toPlainText(), pos)

    def clearHighlighting(self):
        if self.highlightedWords.count == 0:
            return
        cursor = self.textCursor()
        format = QTextCharFormat()
        format.setBackground(QBrush(QColor(46, 47, 48)))
        self.highlightedWords.resetCurrentItem()
        for i in range(self.highlightedWords.count + 1):
            word = self.highlightedWords.getNextItem()
            cursor.setPosition(word.pos)
            cursor.setPosition(word.pos + word.size,QTextCursor.KeepAnchor)
            cursor.mergeCharFormat(format)
        self.highlightedWords.clear()
    
    def findNext(self):
        if self.highlightedWords.count > 0:
            word = self.highlightedWords.getNextItem()
            cursor = self.textCursor()
            cursor.setPosition(word.pos)
            self.setTextCursor(cursor)

    def findPrev(self):
        if self.highlightedWords.count > 0:
            word = self.highlightedWords.getPreviousItem()
            cursor = self.textCursor()
            cursor.setPosition(word.pos)
            self.setTextCursor(cursor)

    def replaceAll(self, text :str, replaceText :str, caseMode :bool):
        if len(text) < 1:
            return
        cursor = self.textCursor()
        regex = QRegExp(text)
        regex.setCaseSensitivity(caseMode)
        pos = 0
        index = regex.indexIn(self.toPlainText(), pos)
        while (index != -1):
            cursor.setPosition(index)
            cursor.setPosition(index+len(text),QTextCursor.KeepAnchor)
            cursor.removeSelectedText()
            cursor.insertText(replaceText)
            pos = index + regex.matchedLength()
            index = regex.indexIn(self.toPlainText(), pos)
        self.setTextCursor(cursor)


    def setFontSize(self, size :int):
        font = QFont()
        font.setPointSize(size)
        self.setFont(font)

    def setFont(self, font: QFont):
        self.lineNumberArea.setFont(font)
        return super().setFont(font)
    
    def resizeEvent(self, event :QResizeEvent):
        QPlainTextEdit.resizeEvent(self, event)
        self.lineNumberArea.resize()

    def highlightCurrentLine(self):
        extraSelections = []
        if not self.isReadOnly():
            selection = QTextEdit.ExtraSelection()
            lineColor = QColor(60, 60, 60)
            selection.format.setBackground(lineColor)
            selection.format.setProperty(QTextFormat.FullWidthSelection, True)
            selection.cursor = self.textCursor()
            selection.cursor.clearSelection()
            extraSelections.append(selection)
        self.setExtraSelections(extraSelections)

    def eventFilter(self, obj, event: QEvent):
        if hasattr(self,'historyTracker'):
            if self.historyTracker.processEvents(event):
                return True
        return super(QPlainTextEdit, self).eventFilter(obj, event)
    
    #Checks Key Press Event
    def keyPressEvent(self, event :QKeyEvent):
        if event.key() == Qt.Key_Return and not event.modifiers() & Qt.ShiftModifier:
            self.handleEnterKey(True)
        else:
            # Call the base class method to handle other key events
            super().keyPressEvent(event)

    #handles the highlighting and formatting of the text and cursors
    def handleEnterKey(self, run):
        run=True
        if run:
            cursor = self.textCursor()
            cursor.movePosition(QTextCursor.StartOfBlock)
            cursor.movePosition(QTextCursor.EndOfBlock, QTextCursor.KeepAnchor)

            selected_text = cursor.selectedText()

            # Tokenize the selected text
            tokens = lex.tokenize(selected_text)

            # Set the format for syntax highlighting
            default_format = QTextCharFormat()
            default_format.setForeground(QColor("white"))  # Default color for text

            # Move the cursor to the beginning of the new line
            cursor.setPosition(cursor.block().position()) 
            #Highlighting on bases of tokens
            for token in tokens:
                # Update the length of the selected text based on the token's length
                selected_length = token.length

                # Set the format & color based on the token type
                if token.type == 'Keyword':
                    char_format = QTextCharFormat()
                    char_format.setForeground(QColor(255, 185, 0))
                elif token.type == 'Keyword2':
                    char_format = QTextCharFormat()
                    char_format.setForeground(QColor(17, 124, 200))
                elif token.type == 'Operator':
                    char_format = QTextCharFormat()
                    char_format.setForeground(QColor(199, 145, 18))
                elif token.type == 'Punctuation':
                    char_format = QTextCharFormat()
                    char_format.setForeground(QColor(240, 223, 11))
                elif token.type == 'String':
                    char_format = QTextCharFormat()
                    char_format.setForeground(QColor(0, 168, 132))
                elif token.type == 'Number':
                    char_format = QTextCharFormat()
                    char_format.setForeground(QColor(212, 119, 12))
                elif token.type == 'Comment':
                    char_format = QTextCharFormat()
                    char_format.setForeground(QColor(212, 216, 231))
                elif token.type == 'Keyword3':
                    char_format = QTextCharFormat()
                    char_format.setForeground(QColor(247, 95, 19))
                elif token.type == 'Library':
                    char_format = QTextCharFormat()
                    char_format.setForeground(QColor(247, 95, 19))
                elif token.type == 'Header':
                    char_format = QTextCharFormat()
                    char_format.setForeground(QColor(247, 95, 19))
                elif token.type == 'Importing_File':
                    char_format = QTextCharFormat()
                    char_format.setForeground(QColor(247, 95, 19))
                elif token.type == 'Library_as':
                    char_format = QTextCharFormat()
                    char_format.setForeground(QColor(247, 95, 19))
                elif token.type == 'From':
                    char_format = QTextCharFormat()
                    char_format.setForeground(QColor(247, 95, 19))
                elif token.type == 'Data_Type':
                    char_format = QTextCharFormat()
                    char_format.setForeground(QColor(168,95,206))
                elif token.type == 'Initializers':
                    char_format = QTextCharFormat()
                    char_format.setForeground(QColor(38, 231, 217))
                elif token.type == 'Unary_Operator':
                    char_format = QTextCharFormat()
                    char_format.setForeground(QColor(150, 235, 20))
                elif token.type=='Library_File':
                    char_format = QTextCharFormat()
                    char_format.setForeground(QColor(193, 141, 39))
                else:
                    char_format = default_format
                # Apply the format to the token
                cursor.movePosition(QTextCursor.Right, QTextCursor.KeepAnchor, token.length+1)
                cursor.mergeCharFormat(char_format)
                # Move the cursor to the next position
                cursor.movePosition(QTextCursor.Right)

            cursor.insertText('\n')
            cursor.mergeCharFormat(default_format)  # Set the format to default (white)
            self.setTextCursor(cursor)
        else:
            # Insert a new line and move the cursor
            cursor = self.textCursor()
            cursor.insertText('\n')
            cursor.mergeCharFormat(default_format)  # Set the format to default (white)
            self.setTextCursor(cursor)


