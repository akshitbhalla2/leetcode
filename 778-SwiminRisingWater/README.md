# 778. Swim in Rising Water

**Difficulty:** Hard<br>
**NeetCode course:** Advanced — Dijkstra's Algorithm<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/swim-in-rising-water/)

---

Given an `n x n` grid of unique elevations, return the minimum water level needed to travel from the top-left cell to the bottom-right cell, moving between adjacent cells.

The solution uses a minimax path search with a min-heap.

**Example 1:**

![A 2-by-2 grid of elevations](https://assets.leetcode.com/uploads/2021/06/29/swim1-grid.jpg)

```
Input: grid = [[0,2],[1,3]]
Output: 3
```

**Example 2:**

![A path through a 5-by-5 grid of elevations](https://assets.leetcode.com/uploads/2021/06/29/swim2-grid-1.jpg)

```
Input: grid = [[0,1,2,3,4],[24,23,22,21,5],[12,13,14,15,16],[11,17,18,19,20],[10,9,8,7,6]]
Output: 16
```
