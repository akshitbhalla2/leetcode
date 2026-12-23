# Last updated: 12/6/2026, 2:05:18 AM
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:

        # Approach 1: Find the midpoint, reverse the second half, then pair
        # Time: O(n)
        # Space: O(1)
        # Find middle
        slow, fast = head, head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Reverse second half
        prv = None
        nxt = slow.next
        while nxt:
            slow.next = prv
            prv = slow
            slow = nxt
            nxt = slow.next

        slow.next = prv

        # Sum twins
        maximum = 0
        left, right = head, slow
        while right:
            maximum = max(maximum, left.val + right.val)
            left = left.next
            right = right.next

        return maximum
