# 695. Max Area of Island

**Difficulty:** Medium<br>
**NeetCode course:** Basic — Matrix DFS<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/max-area-of-island/)

---

An island is a group of horizontally or vertically connected cells with value
`1`. Return the area of the largest island in the grid, or `0` if there is no
land.

**Example 1:**

```
Input: grid = [[0,0,0,0,0,0,0,0],[0,1,1,0,0,0,1,0],[0,1,1,0,0,0,1,0],[0,0,0,0,1,1,0,0]]
Output: 4
```

**Example 2:**

![A grid with islands and the largest island highlighted](https://assets.leetcode.com/uploads/2021/05/01/maxarea1-grid.jpg)

```
Input: grid = [[0,0,1,0,0,0,0,1,0,0,0,0,0],[0,0,0,0,0,0,0,1,1,1,0,0,0],[0,1,1,0,1,0,0,0,0,0,0,0,0],[0,1,0,0,1,1,0,0,1,0,1,0,0],[0,1,0,0,1,1,0,0,1,1,1,0,0],[0,0,0,0,0,0,0,0,0,0,1,0,0],[0,0,0,0,0,0,0,1,1,1,0,0,0],[0,0,0,0,0,0,0,1,1,0,0,0,0]]
Output: 6
```

**Constraints:**

- `1 <= grid.length, grid[i].length <= 50`
- `grid[i][j]` is `0` or `1`.
