# Last updated: 12/8/2026, 1:08:36 AM
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:

        # Approach 1: Recursive preorder traversal
        # Time: O(n)
        # Space: O(n), including the result; recursion stack is O(h)
        # inorder    : left, root, right
        # pre-order  : root, left, right
        # post-order : left, right, root

        result = []

        def preorder(node):
            if not node:
                return

            result.append(node.val)
            preorder(node.left)
            preorder(node.right)

        preorder(root)

        return result