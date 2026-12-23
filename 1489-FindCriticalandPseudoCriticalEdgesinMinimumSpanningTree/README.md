# 1489. Find Critical and Pseudo-Critical Edges in Minimum Spanning Tree

**Difficulty:** Hard<br>
**NeetCode course:** Advanced — Kruskal's Algorithm<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/find-critical-and-pseudo-critical-edges-in-minimum-spanning-tree/)

---

Given a weighted undirected graph, return the indices of its critical edges and pseudo-critical edges across all minimum spanning trees.

The solution compares the minimum spanning tree cost when each edge is excluded or forced, using Kruskal's algorithm and Union-Find.
