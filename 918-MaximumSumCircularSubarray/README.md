# 918. Maximum Sum Circular Subarray

**Difficulty:** Medium<br>
**NeetCode course:** Advanced — Kadane's Algorithm<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/maximum-sum-circular-subarray/)

---

Return the maximum possible sum of a non-empty subarray of a circular array.
If the subarray wraps from the end back to the beginning, it may contain
elements at both ends.

**Example 1:**

```
Input: nums = [1,-2,3,-2]
Output: 3
```

**Example 2:**

```
Input: nums = [5,-3,5]
Output: 10
```

**Example 3:**

```
Input: nums = [3,-1,2,-1]
Output: 4
```

**Constraints:**

- `1 <= nums.length <= 3 * 10^4`
- `-3 * 10^4 <= nums[i] <= 3 * 10^4`
