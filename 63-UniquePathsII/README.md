# 63. Unique Paths II

**Difficulty:** Medium<br>
**NeetCode course:** Basic — 2D DP<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/unique-paths-ii/)

---

A robot moves from the top-left to the bottom-right of a grid, moving only
right or down. Cells marked `1` contain obstacles and cells marked `0` are
open. Return the number of paths that avoid all obstacles.

**Example 1:**

![A 3-by-3 grid with an obstacle in the center](https://assets.leetcode.com/uploads/2020/11/04/robot1.jpg)

```
Input: obstacleGrid = [[0,0,0],[0,1,0],[0,0,0]]
Output: 2
```

**Example 2:**

![A 2-by-2 grid with an obstacle in the upper-right cell](https://assets.leetcode.com/uploads/2020/11/04/robot2.jpg)

```
Input: obstacleGrid = [[0,1],[0,0]]
Output: 1
```

**Constraints:**

- `1 <= obstacleGrid.length, obstacleGrid[i].length <= 100`
- `obstacleGrid[i][j]` is `0` or `1`.
