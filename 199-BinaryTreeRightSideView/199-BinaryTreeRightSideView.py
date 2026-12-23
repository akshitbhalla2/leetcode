# Last updated: 11/29/2026, 1:24:14 AM
from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:

        # Approach 1: Breadth-first search
        # Time: O(n)
        # Space: O(n), including the result
        if not root:
            return []

        results = []
        queue = deque([root])

        while queue:

            level = []
            for _ in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)

                if node.left:
                    queue.append(node.left)

                if node.right:
                    queue.append(node.right)

            # -1 -> right most element for right side view
            #  0 -> left most element for left side view
            results.append(level[-1])

        return results
