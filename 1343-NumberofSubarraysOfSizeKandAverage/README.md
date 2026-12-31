# 1343. Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold

**Difficulty:** Medium<br>
**NeetCode course:** Advanced — Sliding Window Fixed Size<br>
[View on LeetCode](https://leetcode.com/problems/number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/)

---

Return the number of contiguous subarrays of length `k` whose average is at
least `threshold`.

**Example 1:**

```
Input: arr = [2,2,2,2,5,5,5,8], k = 3, threshold = 4
Output: 3
```

**Example 2:**

```
Input: arr = [1,1,1,1,1], k = 1, threshold = 0
Output: 5
```

**Constraints:**

- `1 <= arr.length <= 10^5`
- `1 <= arr[i] <= 10^4`
- `1 <= k <= arr.length`
- `0 <= threshold <= 10^4`
