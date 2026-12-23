# Last updated: 12/22/2026, 7:50:42 PM
1"""
2# Definition for a Node.
3class Node:
4    def __init__(self, val = 0, neighbors = None):
5        self.val = val
6        self.neighbors = neighbors if neighbors is not None else []
7"""
8
9from typing import Optional
10class Solution:
11    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
12
13        clones = {}
14
15        def dfs(n):
16            if n not in clones:
17                clones[n] = Node(n.val)
18                clones[n].neighbors = [dfs(nb) for nb in n.neighbors]
19            return clones[n]
20
21        return dfs(node) if node else None