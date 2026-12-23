# 219. Contains Duplicate II

**Difficulty:** Easy<br>
**NeetCode course:** Advanced — Sliding Window Fixed Size<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/contains-duplicate-ii/)

---

Return `true` if two equal values occur at indices whose absolute difference
is at most `k`.

**Example 1:**

```
Input: nums = [1,2,3,1], k = 3
Output: true
```

**Example 2:**

```
Input: nums = [1,0,1,1], k = 1
Output: true
```

**Example 3:**

```
Input: nums = [1,2,3,1,2,3], k = 2
Output: false
```

**Constraints:**

- `1 <= nums.length <= 10^5`
- `-10^9 <= nums[i] <= 10^9`
- `0 <= k <= 10^5`
