# Last updated: 11/29/2026, 1:42:51 AM
1# Definition for a binary tree node.
2# class TreeNode:
3#     def __init__(self, val=0, left=None, right=None):
4#         self.val = val
5#         self.left = left
6#         self.right = right
7class Solution:
8    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:
9
10        if not root:
11            return False
12
13        targetSum -= root.val
14
15        if not (root.left or root.right):
16            return targetSum == 0
17
18        return self.hasPathSum(root.left, targetSum) or self.hasPathSum(root.right, targetSum)
19        