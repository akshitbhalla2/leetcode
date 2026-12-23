# 167. Two Sum II - Input Array Is Sorted

**Difficulty:** Medium<br>
**NeetCode course:** Advanced — Two Pointers<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/)

---

Given a sorted, 1-indexed array `numbers`, return the indices of two numbers
whose sum is `target`. Exactly one solution exists, and the same element
cannot be used twice. The solution must use constant extra space.

**Example 1:**

```
Input: numbers = [2,7,11,15], target = 9
Output: [1,2]
```

**Example 2:**

```
Input: numbers = [2,3,4], target = 6
Output: [1,3]
```

**Example 3:**

```
Input: numbers = [-1,0], target = -1
Output: [1,2]
```

**Constraints:**

- `2 <= numbers.length <= 3 * 10^4`
- `-1000 <= numbers[i] <= 1000`
- `numbers` is sorted in non-decreasing order.
- `-1000 <= target <= 1000`
- Exactly one solution exists.
