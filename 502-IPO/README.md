# 502. IPO

**Difficulty:** Hard<br>
**NeetCode course:** Advanced — Two Heaps<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/ipo/)

---

Choose at most `k` distinct projects to maximize capital. Each project has
an initial capital requirement and a profit, which is added to available
capital when the project is completed.

**Examples:**

```
Input: k = 2, w = 0, profits = [1,2,3], capital = [0,1,1]
Output: 4

Input: k = 3, w = 0, profits = [1,2,3], capital = [0,1,2]
Output: 6
```

**Constraints:**

- `1 <= k <= 10^5`
- `0 <= w <= 10^9`
- `1 <= n == profits.length == capital.length <= 10^5`
- `0 <= profits[i] <= 10^4`
- `0 <= capital[i] <= 10^9`
