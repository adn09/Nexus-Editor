from classes.datastructures.DoublyLinkList import DoublyLinkList


class CircularLinkList(DoublyLinkList):
    def __init__(self) -> None:
        super().__init__()
        self.currentNode = None
    
    def insertAtHead(self, data):
        super().insertAtHead(data)
        self._joinEnds()

    def insertAtTail(self, data):
        super().insertAtTail(data)
        self._joinEnds()
    
    def _joinEnds(self):
        self.tail.next = self.head
        self.head.prev = self.tail
    
    def getNextItem(self):
        if self.count == 0:
            return None
        if self.currentNode is None:
            self.currentNode = self.head
        else:
            self.currentNode = self.currentNode.next
        return self.currentNode.data
    
    def getPreviousItem(self):
        if self.count == 0:
            return None
        if self.currentNode is None:
            self.currentNode = self.head
        else:
            self.currentNode = self.currentNode.prev
        return self.currentNode.data
    
    def resetCurrentItem(self):
        self.currentNode = None