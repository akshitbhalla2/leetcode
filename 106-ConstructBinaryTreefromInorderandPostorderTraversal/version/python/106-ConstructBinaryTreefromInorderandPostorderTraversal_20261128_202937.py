# Last updated: 11/28/2026, 8:29:37 PM
1# Definition for a binary tree node.
2# class TreeNode:
3#     def __init__(self, val=0, left=None, right=None):
4#         self.val = val
5#         self.left = left
6#         self.right = right
7class Solution:
8    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
9
10        inorder_idx = {val: i for i, val in enumerate(inorder)}
11        post_idx = len(postorder) - 1
12
13        def build(left, right):
14            nonlocal post_idx
15
16            if left > right:
17                return None
18
19            root_val = postorder[post_idx]
20            post_idx -= 1
21
22            root = TreeNode(root_val)
23            mid = inorder_idx[root_val]
24
25            root.right = build(mid + 1, right)
26            root.left = build(left, mid - 1)
27
28            return root
29
30        return build(0, len(inorder) - 1)
31
32
33