import sys
import os
from PyQt5.uic import loadUi
import pywinstyles
from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QKeySequence
from classes.Util import MsgBox
#from classes.datastructures.Stack import *


class Mainwindow(QMainWindow):
    def __init__(self):
        super(Mainwindow,self).__init__()
        loadUi("main.ui",self)
        self.tabWidget.addTab()
        self.FindReplacePane.setVisible(False)
        self.setupEventHandlers()
        
    def setupEventHandlers(self):
        self.actionNew.triggered.connect(self.addTab)
        self.actionOpen.triggered.connect(self.openFile)
        self.actionFind.triggered.connect(lambda: self.FindReplacePaneVisibility(True))
        self.actionFind_Next.triggered.connect(self.findNext)
        self.actionSave_As.triggered.connect(self.saveAs)
        self.actionSave.triggered.connect(self.save)
        self.actionFind_Previous.triggered.connect(self.findPrev)
        self.actionReplace_All.triggered.connect(self.replaceAll)
        self.FindLineEdit.textChanged.connect(self.findAll)
        self.NewFileButton.clicked.connect(self.addTab)
        self.OpenFileButton.clicked.connect(self.openFile)
        self.ReplaceAllButton.clicked.connect(self.replaceAll)
        self.FindNextButton.clicked.connect(self.findNext)
        self.FindPrevButton.clicked.connect(self.findPrev)
        self.FindReplacePaneClose.clicked.connect(lambda: self.FindReplacePaneVisibility(False))
        self.matchCaseCheckBox.stateChanged.connect(self.findAll)
        self.actionNew.setShortcuts(QKeySequence.keyBindings(QKeySequence.New))
        self.actionOpen.setShortcuts(QKeySequence.keyBindings(QKeySequence.Open))
        self.actionFind.setShortcuts(QKeySequence.keyBindings(QKeySequence.Find))
        self.actionSave.setShortcuts(QKeySequence.keyBindings(QKeySequence.Save))
        self.actionFind_Next.setShortcuts(QKeySequence.keyBindings(QKeySequence.FindNext))
        self.actionFind_Previous.setShortcuts(QKeySequence.keyBindings(QKeySequence.FindPrevious))
        
        self.actionCopy.triggered.connect(self.copyText)
        self.actionPaste.triggered.connect(self.pasteText)
        self.actionCut.triggered.connect(self.cutText)
        self.actionCopy.setShortcuts(QKeySequence.keyBindings(QKeySequence.Copy))
        self.actionCut.setShortcuts(QKeySequence.keyBindings(QKeySequence.Cut))
        self.actionPaste.setShortcuts(QKeySequence.keyBindings(QKeySequence.Paste))
        self.CopyButton.clicked.connect(self.copyText)  
        self.PasteButton.clicked.connect(self.pasteText)
        self.CutButton.clicked.connect(self.cutText)
        self.actionExit_3.triggered.connect(self.exitApplication)
    
    def FindReplacePaneVisibility(self, value :bool):
        if value == True:
            self.FindLineEdit.setFocus()
        self.FindReplacePane.setVisible(value)

    def addTab(self):
        self.tabWidget.addTab()

    def findAll(self):
        text = self.FindLineEdit.text()
        caseMode = self.matchCaseCheckBox.isChecked()
        self.tabWidget.currentTab().findAll(text,caseMode)

    def findNext(self):
        self.tabWidget.currentTab().findNext()

    def findPrev(self):
        self.tabWidget.currentTab().findPrev()

    def replaceAll(self):
        text = self.FindLineEdit.text()
        replaceText = self.ReplaceLineEdit.text()
        caseMode = self.matchCaseCheckBox.isChecked()
        self.tabWidget.currentTab().replaceAll(text, replaceText, caseMode)

    def exitApplication():
        QApplication.quit()

    def openFile(self):
        path , _ = QFileDialog.getOpenFileName(self, 'Open a file', "", "")
        if not path:
            return 
        filename = os.path.basename(path)
        with open(path,'r') as file:
            try:
                contents = file.read()
            except:
                MsgBox('Error','Failed to open the file.')
                return
        self.tabWidget.addTab(filename,contents,path)

    def cutText(self):
        selected_text = self.tabWidget.currentTab().textCursor().selectedText()
        self.tabWidget.currentTab().textCursor().removeSelectedText()
        QApplication.clipboard().setText(selected_text)
    def copyText(self):
        selected_text = self.tabWidget.currentTab().textCursor().selectedText()
        QApplication.clipboard().setText(selected_text)
    def pasteText(self):
        text = QApplication.clipboard().text()
        self.tabWidget.currentTab().textCursor().insertText(text)

    def save(self):
        filePath = self.tabWidget.currentTab().filePath
        if not filePath:
            self.saveAs()
        else:
            with open(filePath, 'w') as f:
                f.write(self.tabWidget.currentTab().toPlainText())

    def saveAs(self):
        options = QFileDialog.Options()
        options |= QFileDialog.DontUseNativeDialog
        fileName, _ = QFileDialog.getSaveFileName(self, "Save File", "", "")
        if fileName:
            self.tabWidget.currentTab().filePath = fileName
            index = self.tabWidget.currentIndex()
            self.tabWidget.setTabText(index,os.path.basename(fileName))
            with open(fileName, 'w') as f:
                f.write(self.tabWidget.currentTab().toPlainText())
            self.fileName = fileName
# main

app = QApplication(sys.argv)
window = Mainwindow()
pywinstyles.apply_style(window,"dark")
window.show()
sys.exit(app.exec_())
