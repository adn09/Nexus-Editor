class LinkList():

    class Node():
        def __init__(self, data) -> None:
            self.data = data
            self.next = None

    def __init__(self) -> None:
        self.head = None
        self.tail = None
        self.count = 0

    def isEmpty(self):
        return self.head == None
    
    def insertAtHead(self, data):
        node = LinkList.Node(data)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            node.next = self.head
            self.head = node
        self.count+=1

    def insertAtTail(self, data):
        node = LinkList.Node(data)
        temp = self.head
        if temp is None:
            self.head = node
            return

        while temp.next is not None:
            temp = temp.next
        temp.next = node
        self.tail = node
        self.count+=1

    def removeAtHead(self):
        if not self.isEmpty():
            self.head = self.head.next
            if self.head == None:
                self.tail = None
            self.count-=1

            
    def clear(self):
        self.head = None
        self.count = 0
    def print(self):
        node = self.head
        while node is not None:
            print(node.data)
            node = node.next
