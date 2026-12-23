# Last updated: 11/27/2026, 9:24:38 PM
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        # Recursive approach:
        # Time: O(h)
        # Space: O(h) for the recursion stack
        if not root:
            return TreeNode(val)

        if val < root.val:
            root.left = self.insertIntoBST(root.left, val)
        elif val > root.val:
            root.right = self.insertIntoBST(root.right, val)

        return root

        # Iterative approach:
        # Time: O(h)
        # Space: O(1) auxiliary
        # def insertIntoBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        #     if not root:
        #         return TreeNode(val)
        #
        #     node = root
        #     while True:
        #         if val < node.val:
        #             if not node.left:
        #                 node.left = TreeNode(val)
        #                 break
        #             node = node.left
        #         elif val > node.val:
        #             if not node.right:
        #                 node.right = TreeNode(val)
        #                 break
        #             node = node.right
        #         else:
        #             break
        #     return root