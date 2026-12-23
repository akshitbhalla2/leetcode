# 1584. Min Cost to Connect All Points

**Difficulty:** Medium<br>
**NeetCode course:** Advanced — Prim's Algorithm<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/min-cost-to-connect-all-points/)

---

Given points on a 2D plane, connect all points with edges whose costs are their Manhattan distances. Return the minimum total cost that makes the points connected.

The active solution uses Kruskal's algorithm with Union-Find; Prim's algorithm is kept as a commented alternative.

**Example:**

![Five points on a coordinate plane](https://assets.leetcode.com/uploads/2020/08/26/d.png)

```
Input: points = [[0,0],[2,2],[3,10],[5,2],[7,0]]
Output: 20
```

![The points connected with minimum total Manhattan distance](https://assets.leetcode.com/uploads/2020/08/26/c.png)
