# Last updated: 11/27/2026, 11:28:09 PM
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:

        # Approach 1: Recursive deletion
        # Time: O(h)
        # Space: O(h) for the recursion stack
        # A skewed BST can make recursion depth O(n) and exceed Python's recursion limit.
        if not root:
            return None

        if key < root.val:
            root.left = self.deleteNode(root.left, key)
        elif key > root.val:
            root.right = self.deleteNode(root.right, key)
        else:
            if not root.left:
                return root.right
            if not root.right:
                return root.left

            successor = root.right
            while successor.left:
                successor = successor.left
            root.val = successor.val
            root.right = self.deleteNode(root.right, successor.val)

        return root

        # # Approach 2: Iterative deletion
        # # Time: O(h)
        # # Space: O(1) auxiliary
        # parent = None
        # node = root
        #
        # while node and node.val != key:
        #     parent = node
        #     node = node.left if key < node.val else node.right
        #
        # if not node:
        #     return root
        #
        # if node.left and node.right:
        #     successor_parent = node
        #     successor = node.right
        #     while successor.left:
        #         successor_parent = successor
        #         successor = successor.left
        #     node.val = successor.val
        #     parent = successor_parent
        #     node = successor
        #
        # child = node.left or node.right
        # if not parent:
        #     return child
        # if parent.left is node:
        #     parent.left = child
        # else:
        #     parent.right = child
        # return root