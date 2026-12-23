# Last updated: 11/29/2026, 12:12:18 AM
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:

        inorder_idx = {val: i for i, val in enumerate(inorder)}
        post_idx = len(postorder) - 1

        # Approach 1: Recursive tree construction with an inorder index map
        # Time: O(n)
        # Space: O(n) for the map, tree, and recursion stack
        # A skewed tree can make recursion depth O(n) and exceed Python's recursion limit.
        def build(left, right):
            nonlocal post_idx

            if left > right:
                return None

            root_val = postorder[post_idx]
            post_idx -= 1

            root = TreeNode(root_val)

            if left == right:
                return root

            mid = inorder_idx[root_val]

            root.right = build(mid + 1, right)
            root.left = build(left, mid - 1)

            return root

        return build(0, len(inorder) - 1)
