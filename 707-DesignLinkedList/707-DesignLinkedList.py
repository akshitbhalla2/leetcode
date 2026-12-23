# Last updated: 11/18/2026, 1:50:07 AM
class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

class MyLinkedList:

    # Approach 1: Singly linked list with head, tail, and tracked size
    # Time: get/addAtIndex/deleteAtIndex O(n); addAtHead/addAtTail O(1)
    # Space: O(n)
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0


    def get(self, index: int) -> int:
        if (index < 0) or (index >= self.size):
            return -1

        cur = self.head
        for _ in range(index):
            cur = cur.next

        return cur.val


    def addAtHead(self, val: int) -> None:
        return self.addAtIndex(0, val)


    def addAtTail(self, val: int) -> None:
        return self.addAtIndex(self.size, val)


    def addAtIndex(self, index: int, val: int) -> None:
        if (index < 0) or (index > self.size):
            return

        node = ListNode(val)

        if index == 0:
            node.next = self.head
            self.head = node
            if self.tail is None:
                self.tail = node

        elif index == self.size:
            if self.tail is None:
                self.head = node
            else:
                self.tail.next = node
            self.tail = node

        else:
            cur = self.head
            for _ in range(index-1):
                cur = cur.next
            node.next = cur.next
            cur.next = node

        self.size += 1



    def deleteAtIndex(self, index: int) -> None:
        if (index < 0) or (index >= self.size):
            return

        if index == 0:
            self.head = self.head.next
            if self.head is None:
                self.tail = None

        elif index == self.size - 1:
            cur = self.head
            for _ in range(index - 1):
                cur = cur.next
            cur.next = None
            self.tail = cur

        else:
            cur = self.head
            for _ in range(index - 1):
                cur = cur.next
            cur.next = cur.next.next

        self.size -= 1


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)
