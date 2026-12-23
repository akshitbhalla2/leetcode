# 733. Flood Fill

**Difficulty:** Easy<br>
**NeetCode course:** Basic — Matrix DFS<br>
[View on LeetCode](https://leetcode.com/problems/flood-fill/)

---

Starting from `(sr, sc)`, recolor the pixel and all horizontally or vertically
connected pixels with its original color. Return the updated image.

**Example 1:**

![The image before and after flood fill](https://assets.leetcode.com/uploads/2021/06/01/flood1-grid.jpg)

```
Input: image = [[1,1,1],[1,1,0],[1,0,1]], sr = 1, sc = 1, color = 2
Output: [[2,2,2],[2,2,0],[2,0,1]]
```

**Example 2:**

```
Input: image = [[0,0,0],[0,0,0]], sr = 0, sc = 0, color = 0
Output: [[0,0,0],[0,0,0]]
```

**Constraints:**

- `m == image.length`
- `n == image[i].length`
- `1 <= m, n <= 50`
- `0 <= image[i][j], color < 2^16`
- `0 <= sr < m`
- `0 <= sc < n`
