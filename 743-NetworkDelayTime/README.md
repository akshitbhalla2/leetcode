# 743. Network Delay Time

**Difficulty:** Medium<br>
**NeetCode course:** Advanced — Dijkstra's Algorithm<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/network-delay-time/)

---

Given a directed, weighted network and a starting node, return the time it takes for the signal to reach every node. If any node cannot be reached, return `-1`.

The solution uses Dijkstra's algorithm with a min-heap.

**Example:**

![A directed network with weighted edges](https://assets.leetcode.com/uploads/2019/05/23/931_example_1.png)

```
Input: times = [[2,1,1],[2,3,1],[3,4,1]], n = 4, k = 2
Output: 2
```
