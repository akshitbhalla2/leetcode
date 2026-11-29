# Last updated: 11/28/2026, 8:46:21 PM
1# Definition for a binary tree node.
2# class TreeNode:
3#     def __init__(self, val=0, left=None, right=None):
4#         self.val = val
5#         self.left = left
6#         self.right = right
7class Solution:
8    def constructFromPrePost(self, preorder: list[int], postorder: list[int]) -> TreeNode | None:
9
10        postorder_idx = {val: i for i, val in enumerate(postorder)}
11        pre_idx = 0
12
13        def build(left, right):
14            nonlocal pre_idx
15
16            if left > right:
17                return None
18
19            root_val = preorder[pre_idx]
20            pre_idx += 1
21
22            root = TreeNode(root_val)
23            
24            if left == right:
25                return root
26
27            mid = postorder_idx[preorder[pre_idx]]
28
29            root.left = build(left, mid)
30            root.right = build(mid + 1, right - 1)
31
32            return root
33
34        return build(0, len(postorder) - 1)
35        