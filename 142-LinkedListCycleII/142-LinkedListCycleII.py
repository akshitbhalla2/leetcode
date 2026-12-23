# Last updated: 12/22/2026, 7:46:42 PM
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None


class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:

        # Approach 1: Floyd's cycle detection
        # Time: O(n)
        # Space: O(1)
        slow = fast = head

        while fast and fast.next:

            slow, fast = slow.next, fast.next.next

            if slow is fast:
                while head is not slow:
                    head, slow = head.next, slow.next

                return head

        return None
