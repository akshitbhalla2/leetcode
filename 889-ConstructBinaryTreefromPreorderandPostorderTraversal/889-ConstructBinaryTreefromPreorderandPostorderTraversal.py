# Last updated: 11/28/2026, 11:44:38 PM
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def constructFromPrePost(self, preorder: list[int], postorder: list[int]) -> TreeNode | None:

        # A unique binary tree exists only if it is full (all nodes have 0 or 2 children)

        # Approach 1: Recursive construction; assign a single child to the left
        # Time: O(n)
        # Space: O(n) for the index map, recursion stack, and tree
        postorder_idx = {val: i for i, val in enumerate(postorder)}
        pre_idx = 0

        def build(left, right):
            nonlocal pre_idx

            if left > right:
                return None

            root_val = preorder[pre_idx]
            pre_idx += 1

            root = TreeNode(root_val)

            if left == right:
                return root

            # Tie-breaker: assume the next preorder node is the LEFT child's root
            mid = postorder_idx[preorder[pre_idx]]

            root.left = build(left, mid)
            root.right = build(mid + 1, right - 1)

            return root

        return build(0, len(postorder) - 1)

        # # Approach 2: Recursive construction; assign a single child to the right
        # # Time: O(n)
        # # Space: O(n) for the index map, recursion stack, and tree
        # preorder_idx = {val: i for i, val in enumerate(preorder)}
        # post_idx = len(postorder) - 1
        #
        # def build(left, right):
        #     nonlocal post_idx
        #
        #     if left > right:
        #         return None
        #
        #     root_val = postorder[post_idx]
        #     post_idx -= 1
        #
        #     root = TreeNode(root_val)
        #
        #     if left == right:
        #         return root
        #
        #     # Tie-breaker: assume the next postorder node (going backward) is the RIGHT child's root
        #     mid = preorder_idx[postorder[post_idx]]
        #
        #     root.right = build(mid, right)
        #     root.left = build(left + 1, mid - 1)
        #
        #     return root
        #
        # return build(0, len(preorder) - 1)
