# 1091. Shortest Path in Binary Matrix

**Difficulty:** Medium<br>
**NeetCode course:** Basic — Matrix BFS<br>
[View on LeetCode](https://leetcode.com/problems/shortest-path-in-binary-matrix/)

---

Find the shortest path from the top-left to the bottom-right of a binary grid.
You may move in any of the eight surrounding directions, but only through
cells with value `0`. The path length counts both endpoints; return `-1` if
no path exists.

**Example 1:**

```
Input: grid = [[0,1],[1,0]]
Output: 2
```

**Example 2:**

```
Input: grid = [[0,0,0],[1,1,0],[1,1,0]]
Output: 4
```

**Example 3:**

```
Input: grid = [[1,0,0],[1,1,0],[1,1,0]]
Output: -1
```

**Constraints:**

- `1 <= grid.length == grid[i].length <= 100`
- `grid[i][j]` is `0` or `1`.
