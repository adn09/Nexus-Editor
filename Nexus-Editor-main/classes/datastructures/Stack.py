from classes.datastructures.LinkList import LinkList


class Stack():
    def __init__(self) -> None:
        self.list = LinkList()

    def push(self, data):
        self.list.insertAtHead(data)

    def seek(self):
        return self.list.head

    def pop(self):
        if self.isEmpty():
            return None
        data = self.seek()
        self.list.removeAtHead()
        return data

    def isEmpty(self):
        return self.list.isEmpty()

    def print(self):
        self.list.print()

    def size(self):
        return self.list.count
    
    def clear(self):
        self.list.clear()
