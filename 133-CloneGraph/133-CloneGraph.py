# Last updated: 12/22/2026, 7:50:42 PM
"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from typing import Optional


class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        clones = {}

        def dfs(current):
            if current not in clones:
                clones[current] = Node(current.val)
                clones[current].neighbors = [
                    dfs(neighbor) for neighbor in current.neighbors
                ]
            return clones[current]

        # Time: O(V + E)
        # Space: O(V + E) including the cloned graph; O(V) auxiliary
        return dfs(node) if node else None
