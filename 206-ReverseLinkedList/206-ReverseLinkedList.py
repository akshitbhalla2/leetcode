# Last updated: 11/15/2026, 9:58:17 PM
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:

        # Approach 1: Iterative pointer reversal
        # Time: O(n)
        # Space: O(1)
        prv, cur = None, head
        while cur:
            nxt = cur.next
            cur.next = prv
            prv, cur = cur, nxt

        return prv
