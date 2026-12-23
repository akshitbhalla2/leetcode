# 994. Rotting Oranges

**Difficulty:** Medium<br>
**NeetCode course:** Basic — Matrix BFS<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/rotting-oranges/)

---

In a grid, `0` represents an empty cell, `1` a fresh orange, and `2` a rotten
orange. Each minute, fresh oranges adjacent horizontally or vertically to a
rotten orange become rotten. Return the minimum time until no fresh oranges
remain, or `-1` if some can never rot.

**Example 1:**

![The spread of rot through a grid of oranges](https://assets.leetcode.com/uploads/2019/02/16/oranges.png)

```
Input: grid = [[2,1,1],[1,1,0],[0,1,1]]
Output: 4
```

**Example 2:**

```
Input: grid = [[2,1,1],[0,1,1],[1,0,1]]
Output: -1
```

**Example 3:**

```
Input: grid = [[0,2]]
Output: 0
```

**Constraints:**

- `1 <= grid.length, grid[i].length <= 10`
- `grid[i][j]` is `0`, `1`, or `2`.
