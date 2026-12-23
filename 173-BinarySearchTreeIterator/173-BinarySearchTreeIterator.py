# Last updated: 12/8/2026, 9:07:19 PM
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class BSTIterator:

    # Approach 1: Lazy inorder traversal with an explicit stack
    # __init__: O(1) time; next: O(h) worst case and O(1) amortized; hasNext: O(1)
    # Space: O(h)
    def __init__(self, root: TreeNode | None):
        self.stack = [(root, False)] if root else []

    def _expand(self, node):
        # Push in REVERSE of the desired visit order (stack is LIFO).
        # In-order: left -> node -> right
        if node.right: self.stack.append((node.right, False))
        self.stack.append((node, True))
        if node.left: self.stack.append((node.left, False))

    def next(self) -> int:
        while True:
            node, ready = self.stack.pop()
            if ready:
                return node.val
            self._expand(node)

    def hasNext(self) -> bool:
        return bool(self.stack)


# Your BSTIterator object will be instantiated and called as such:
# obj = BSTIterator(root)
# param_1 = obj.next()
# param_2 = obj.hasNext()
