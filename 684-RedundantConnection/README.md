# 684. Redundant Connection

**Difficulty:** Medium<br>
**NeetCode course:** Advanced — Union-Find<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/redundant-connection/)

---

An undirected graph began as a tree and then one additional edge was added.
Return the edge that can be removed to make the graph a tree. If multiple
edges qualify, return the one that appears last in the input.

**Example 1:**

![A three-node graph with a redundant edge](https://assets.leetcode.com/uploads/2021/05/02/reduntant1-1-graph.jpg)

```
Input: edges = [[1,2],[1,3],[2,3]]
Output: [2,3]
```

**Example 2:**

![A five-node graph with a redundant edge](https://assets.leetcode.com/uploads/2021/05/02/reduntant1-2-graph.jpg)

```
Input: edges = [[1,2],[2,3],[3,4],[1,4],[1,5]]
Output: [1,4]
```

**Constraints:**

- `n == edges.length`
- `3 <= n <= 1000`
- Nodes are labeled from `1` to `n`.
- The graph is connected and has no repeated edges.
