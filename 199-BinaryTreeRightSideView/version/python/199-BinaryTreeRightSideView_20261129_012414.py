# Last updated: 11/29/2026, 1:24:14 AM
1from collections import deque
2
3# Definition for a binary tree node.
4# class TreeNode:
5#     def __init__(self, val=0, left=None, right=None):
6#         self.val = val
7#         self.left = left
8#         self.right = right
9class Solution:
10    def rightSideView(self, root: TreeNode | None) -> list[int]:
11
12        if not root:
13            return []
14        
15        results = []
16        queue = deque([root])
17
18        while queue:
19
20            level = []
21            for _ in range(len(queue)):
22                node = queue.popleft()
23                level.append(node.val)
24
25                if node.left:
26                    queue.append(node.left)
27
28                if node.right:
29                    queue.append(node.right)
30
31            results.append(level[-1])
32
33        return results  
34        
35        