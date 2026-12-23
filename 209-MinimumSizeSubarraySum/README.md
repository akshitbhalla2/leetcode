# 209. Minimum Size Subarray Sum

**Difficulty:** Medium<br>
**NeetCode course:** Advanced — Sliding Window Variable Size<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/minimum-size-subarray-sum/)

---

Given an array of positive integers `nums` and a positive integer `target`,
return the minimal length of a contiguous subarray whose sum is at least
`target`. Return `0` if no such subarray exists.

**Example 1:**

```
Input: target = 7, nums = [2,3,1,2,4,3]
Output: 2
```

**Example 2:**

```
Input: target = 4, nums = [1,4,4]
Output: 1
```

**Example 3:**

```
Input: target = 11, nums = [1,1,1,1,1,1,1,1]
Output: 0
```

**Constraints:**

- `1 <= target <= 10^9`
- `1 <= nums.length <= 10^5`
- `1 <= nums[i] <= 10^4`
