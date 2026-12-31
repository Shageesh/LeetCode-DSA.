class Node:
    def __init__(self, val=0):
        self.val = val
        self.next = None


class MyLinkedList:

    def __init__(self):
        self.head = Node()
        self.size = 0

    def get(self, index: int) -> int:
        if index < 0 or index >= self.size:
            return -1

        curr = self.head.next

        for i in range(index):
            curr = curr.next

        return curr.val

    def addAtHead(self, val: int) -> None:
        new = Node(val)

        new.next = self.head.next
        self.head.next = new

        self.size += 1

    def addAtTail(self, val: int) -> None:
        curr = self.head

        while curr.next:
            curr = curr.next

        curr.next = Node(val)
        self.size += 1

    def addAtIndex(self, index: int, val: int) -> None:
        if index < 0 or index > self.size:
            return

        curr = self.head

        for i in range(index):
            curr = curr.next

        new = Node(val)

        new.next = curr.next
        curr.next = new

        self.size += 1

    def deleteAtIndex(self, index: int) -> None:
        if index < 0 or index >= self.size:
            return

        curr = self.head

        for i in range(index):
            curr = curr.next

        curr.next = curr.next.next

        self.size -= 1