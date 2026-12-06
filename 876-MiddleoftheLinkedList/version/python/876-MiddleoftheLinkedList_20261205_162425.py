# Last updated: 12/5/2026, 4:24:25 PM
1# Definition for singly-linked list.
2# class ListNode:
3#     def __init__(self, val=0, next=None):
4#         self.val = val
5#         self.next = next
6class Solution:
7    def middleNode(self, head: ListNode | None) -> ListNode | None:
8
9        fast, slow = head, head
10
11        while fast and fast.next:
12            slow = slow.next
13            fast = fast.next.next
14
15        return slow
16        