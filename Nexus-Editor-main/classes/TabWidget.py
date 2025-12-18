from PyQt5.QtWidgets import *
from PySide6.QtGui import QTextDocument
from classes.Editor import Editor

class TabWidget(QTabWidget):
    def __init__(self , parent=None):
        super(QTabWidget, self).__init__(parent)
        self.setTabsClosable(True)
        self.tabCloseRequested.connect(self.closeTabHandler)

    def closeTabHandler(self,index:int):
        if self.widget(index).filePath == None:
            print()
        self.removeTab(index)

    def addTab(self,name=None,content=None,path = None):
        if name is None:
            name = "untitled~" + str(self.count() + 1) 
        editor = Editor(content,None,path)
        index =  QTabWidget.addTab(self,editor,name)
        self.setCurrentIndex(index)

    def currentTab(self) -> Editor:
        return self.currentWidget()
    
    