# Last updated: 11/18/2026, 1:50:07 AM
class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

class MyLinkedList:

    # Approach 1: Singly linked list with dummy head, tail, and tracked size
    # Time: get/addAtIndex/deleteAtIndex O(n); addAtHead/addAtTail O(1)
    # Space: O(n)
    def __init__(self):
        self.dummy = ListNode(0)
        # An empty list has its tail at the dummy head.
        self.tail = self.dummy
        self.size = 0


    def get(self, index: int) -> int:
        if (index < 0) or (index >= self.size):
            return -1

        cur = self.dummy.next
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

        if index == self.size:
            previous = self.tail
        else:
            previous = self.dummy
            for _ in range(index):
                previous = previous.next

        node = ListNode(val, previous.next)
        previous.next = node
        if index == self.size:
            self.tail = node

        self.size += 1



    def deleteAtIndex(self, index: int) -> None:
        if (index < 0) or (index >= self.size):
            return

        previous = self.dummy
        for _ in range(index):
            previous = previous.next

        node = previous.next
        previous.next = node.next
        if node is self.tail:
            self.tail = previous

        self.size -= 1


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)
