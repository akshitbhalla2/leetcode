# Last updated: 11/15/2026, 5:22:09 PM
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def searchBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:

        # Approach 1: Iterative search
        # Time: O(h)
        # Space: O(1) auxiliary
        node = root
        while node and node.val != val:
            node = node.left if val < node.val else node.right
        return node

        # # Approach 2: Recursive search
        # # Time: O(h)
        # # Space: O(h) for the recursion stack
        # # A skewed BST can make recursion depth O(n) and exceed Python's recursion limit.
        # if not root:
        #     return None
        # if root.val == val:
        #     return root
        # if root.val < val:
        #     return self.searchBST(root.right, val)
        # return self.searchBST(root.left, val)