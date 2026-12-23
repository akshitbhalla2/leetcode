# Last updated: 12/5/2026, 4:24:25 PM
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:

        # Approach 1: Slow and fast pointers
        # Time: O(n)
        # Space: O(1)
        fast, slow = head, head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        return slow
