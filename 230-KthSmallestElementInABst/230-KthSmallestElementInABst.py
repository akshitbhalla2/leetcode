# Last updated: 11/28/2026, 1:41:21 AM
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:

        # Recursive inorder with a result list:
        # Time: O(h + k), worst case O(n)
        # Space: O(h + k) for the recursion stack and result list
        # result = []
        #
        # def inorder(node):
        #     if not node:
        #         return
        #
        #     inorder(node.left)
        #
        #     if len(result) < k:
        #         result.append(node.val)
        #     elif len(result) == k:
        #         return
        #
        #     inorder(node.right)
        #
        # inorder(root)
        # return result[-1]

        # Iterative inorder: O(h + k) time, O(h) space
        stack = []
        node = root

        while node or stack:
            while node:
                stack.append(node)
                node = node.left

            node = stack.pop()
            k -= 1
            if k == 0:
                return node.val

            node = node.right