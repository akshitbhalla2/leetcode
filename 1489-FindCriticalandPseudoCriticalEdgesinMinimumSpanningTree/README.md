# 1489. Find Critical and Pseudo-Critical Edges in Minimum Spanning Tree

**Difficulty:** Hard<br>
**NeetCode course:** Advanced — Kruskal's Algorithm<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/find-critical-and-pseudo-critical-edges-in-minimum-spanning-tree/)

---

Given a weighted undirected graph, return the indices of its critical edges and pseudo-critical edges across all minimum spanning trees.

The solution compares the minimum spanning tree cost when each edge is excluded or forced, using Kruskal's algorithm and Union-Find.

**Example 1:**

![A weighted graph with five vertices](https://assets.leetcode.com/uploads/2020/06/04/ex1.png)

```
Input: n = 5, edges = [[0,1,1],[1,2,1],[2,3,2],[0,3,2],[0,4,3],[3,4,3],[1,4,6]]
Output: [[0,1],[2,3,4,5]]
```

The minimum spanning trees for this graph:

![The minimum spanning trees of the example graph](https://assets.leetcode.com/uploads/2020/06/04/msts.png)

**Example 2:**

![A four-vertex graph with equal edge weights](https://assets.leetcode.com/uploads/2020/06/04/ex2.png)

```
Input: n = 4, edges = [[0,1,1],[1,2,1],[2,3,1],[0,3,1]]
Output: [[],[0,1,2,3]]
```
