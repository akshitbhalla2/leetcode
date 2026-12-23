# 1514. Path with Maximum Probability

**Difficulty:** Medium<br>
**NeetCode course:** Advanced — Dijkstra's Algorithm<br>
[View on LeetCode](https://leetcode.com/problems/path-with-maximum-probability/)

---

Given an undirected graph whose edges have success probabilities, return the maximum probability of reaching `end_node` from `start_node`. Return `0.0` if no path exists.

The solution uses a max-probability-first heap search.

**Example 1:**

![A graph with probabilities on its edges](https://assets.leetcode.com/uploads/2019/09/20/1558_ex1.png)

```
Input: n = 3, edges = [[0,1],[1,2],[0,2]], succProb = [0.5,0.5,0.2], start = 0, end = 2
Output: 0.25000
```

**Example 2:**

![A graph with a higher probability on the direct edge](https://assets.leetcode.com/uploads/2019/09/20/1558_ex2.png)

```
Input: n = 3, edges = [[0,1],[1,2],[0,2]], succProb = [0.5,0.5,0.3], start = 0, end = 2
Output: 0.30000
```

**Example 3:**

![A graph with no path to the destination](https://assets.leetcode.com/uploads/2019/09/20/1558_ex3.png)

```
Input: n = 3, edges = [[0,1]], succProb = [0.5], start = 0, end = 2
Output: 0.00000
```
