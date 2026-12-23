# Last updated: 11/28/2026, 1:16:38 AM
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:

        # Approach 1: Bottom-up height check
        # Time: O(n)
        # Space: O(h) recursion stack; O(n) worst case
        # A skewed tree can make recursion depth O(n) and exceed Python's recursion limit.
        def height(node):

            if not node:
                return 0

            left = height(node.left)
            if left == -1:
                return -1

            right = height(node.right)
            if right == -1:
                return -1

            if abs(left - right) > 1:
                return -1

            return 1 + max(left, right)

        return height(root) != -1
