# Last updated: 12/6/2026, 2:05:18 AM
1# Definition for singly-linked list.
2# class ListNode:
3#     def __init__(self, val=0, next=None):
4#         self.val = val
5#         self.next = next
6class Solution:
7    def pairSum(self, head: ListNode | None) -> int:
8
9        # Find middle
10        slow, fast = head, head
11        while fast and fast.next:
12            slow = slow.next
13            fast = fast.next.next
14        
15        # Reverse second half
16        prv = None
17        nxt = slow.next
18        while nxt:
19            slow.next = prv
20            prv = slow
21            slow = nxt
22            nxt = slow.next
23        
24        slow.next = prv
25
26        # Sum twins
27        maximum = 0
28        left, right = head, slow
29        while right:
30            maximum = max(maximum, left.val + right.val)
31            left = left.next
32            right = right.next
33
34        return maximum
35
36
37
38
39