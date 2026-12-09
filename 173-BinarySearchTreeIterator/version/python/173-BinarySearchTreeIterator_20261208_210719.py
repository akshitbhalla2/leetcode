# Last updated: 12/8/2026, 9:07:19 PM
1# Definition for a binary tree node.
2# class TreeNode:
3#     def __init__(self, val=0, left=None, right=None):
4#         self.val = val
5#         self.left = left
6#         self.right = right
7class BSTIterator:
8
9    def __init__(self, root: TreeNode | None):
10        self.stack = [(root, False)] if root else []
11
12    def _expand(self, node):
13        # Push in REVERSE of the desired visit order (stack is LIFO).
14        # In-order: left -> node -> right
15        if node.right: self.stack.append((node.right, False))
16        self.stack.append((node, True))
17        if node.left: self.stack.append((node.left, False))
18
19    def next(self) -> int:
20        while True:
21            node, ready = self.stack.pop()
22            if ready:
23                return node.val
24            self._expand(node)
25        
26    def hasNext(self) -> bool:
27        return bool(self.stack)        
28
29
30# Your BSTIterator object will be instantiated and called as such:
31# obj = BSTIterator(root)
32# param_1 = obj.next()
33# param_2 = obj.hasNext()