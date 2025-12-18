class DoublyLinkList():

    class Node():
        def __init__(self, data) -> None:
            self.data = data
            self.next = None
            self.prev = None

    def __init__(self) -> None:
        self.head = None
        self.tail = None
        self.count = 0

    def isEmpty(self):
        return self.head == None
    
    def insertAtHead(self, data):
        node = DoublyLinkList.Node(data)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            node.next = self.head
            self.head.prev = node
            self.head = node
        self.count+=1

    def insertAtTail(self, data):
        node = DoublyLinkList.Node(data)
        if self.head is None:
            self.head = node
            self.tail = node
            return
        self.tail.next = node
        node.prev = self.tail
        self.tail = node
        self.count+=1

    def removeAtHead(self):
        if not self.isEmpty():
            self.head = self.head.next
            self.head.prev = None
            if self.head == None:
                self.tail = None
            self.count-=1


    def print(self):
        node = self.head
        while node is not None:
            print(node.data)
            node = node.next
    
    def clear(self):
        self.head = None
        self.tail = None
        self.count = 0