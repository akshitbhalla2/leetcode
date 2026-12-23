# 80. Remove Duplicates from Sorted Array II

**Difficulty:** Medium<br>
**NeetCode course:** Advanced — Two Pointers<br>
[View on LeetCode](https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/)

---

Given a sorted array `nums`, remove duplicates in-place so each unique
element appears at most twice. Return the number of elements remaining in the
array's valid prefix.

**Example 1:**

```
Input: nums = [1,1,1,2,2,3]
Output: 5, nums = [1,1,2,2,3,_]
```

**Example 2:**

```
Input: nums = [0,0,1,1,1,1,2,3,3]
Output: 7, nums = [0,0,1,1,2,3,3,_,_]
```

**Constraints:**

- `1 <= nums.length <= 3 * 10^4`
- `-10^4 <= nums[i] <= 10^4`
- `nums` is sorted in non-decreasing order.
