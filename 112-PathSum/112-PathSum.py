# Last updated: 11/29/2026, 1:42:51 AM
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:

        if not root:
            return False

        targetSum -= root.val

        if not (root.left or root.right):
            return targetSum == 0

        # Approach 1: Recursive depth-first search
        # Time: O(n) worst case
        # Space: O(h) recursion stack; O(n) worst case
        # A skewed tree can make recursion depth O(n) and exceed Python's recursion limit.
        return self.hasPathSum(root.left, targetSum) or self.hasPathSum(root.right, targetSum)
