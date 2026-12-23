# 724. Find Pivot Index

**Difficulty:** Easy<br>
**NeetCode course:** Advanced — Prefix Sums<br>
[View on LeetCode](https://leetcode.com/problems/find-pivot-index/)

---

Given an integer array `nums`, return the leftmost index where the sum of the
values to its left equals the sum of the values to its right. If no such index
exists, return `-1`.

**Example 1:**

```
Input: nums = [1,7,3,6,5,6]
Output: 3
```

**Example 2:**

```
Input: nums = [1,2,3]
Output: -1
```

**Example 3:**

```
Input: nums = [2,1,-1]
Output: 0
```

**Constraints:**

- `1 <= nums.length <= 10^4`
- `-1000 <= nums[i] <= 1000`
