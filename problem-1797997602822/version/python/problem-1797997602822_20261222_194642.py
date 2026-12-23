# Last updated: 12/22/2026, 7:46:42 PM
1# Definition for singly-linked list.
2# class ListNode:
3#     def __init__(self, x):
4#         self.val = x
5#         self.next = None
6
7class Solution:
8    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
9
10        slow = fast = head
11
12        while fast and fast.next:
13            
14            slow, fast = slow.next, fast.next.next
15
16            if slow is fast:
17                while head is not slow:
18                    head, slow = head.next, slow.next
19            
20                return head
21
22        return None