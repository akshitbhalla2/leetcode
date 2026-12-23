# 304. Range Sum Query 2D - Immutable

**Difficulty:** Medium<br>
**NeetCode course:** Advanced — Prefix Sums<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/range-sum-query-2d-immutable/)

---

Given a 2D matrix, handle multiple queries that calculate the sum of elements
inside a rectangle, inclusive of its upper-left and lower-right corners.

Implement the `NumMatrix` class:

- `NumMatrix(int[][] matrix)` initializes the object with the integer matrix.
- `sumRegion(row1, col1, row2, col2)` returns the sum of the elements in the
  rectangle from `(row1, col1)` to `(row2, col2)`, inclusive.

**Example:**

![A matrix with the queried rectangle highlighted](https://assets.leetcode.com/uploads/2021/03/14/sum-grid.jpg)

```
Input:
["NumMatrix", "sumRegion", "sumRegion", "sumRegion"]
[[[[3, 0, 1, 4, 2],
   [5, 6, 3, 2, 1],
   [1, 2, 0, 1, 5],
   [4, 1, 0, 1, 7],
   [1, 0, 3, 0, 5]]],
 [2, 1, 4, 3],
 [1, 1, 2, 2],
 [1, 2, 2, 4]]
Output: [null, 8, 11, 12]
```

**Constraints:**

- `m == matrix.length`
- `n == matrix[i].length`
- `1 <= m, n <= 200`
- `-10^4 <= matrix[i][j] <= 10^4`
- At most `10^4` calls will be made to `sumRegion`.
