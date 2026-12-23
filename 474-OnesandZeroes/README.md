# 474. Ones and Zeroes

**Difficulty:** Medium<br>
**NeetCode course:** Advanced — 0/1 Knapsack<br>
[View on LeetCode](https://leetcode.com/problems/ones-and-zeroes/)

---

Given an array of binary strings `strs` and two integers `m` and `n`, return the size of the largest subset containing at most `m` zeroes and `n` ones.

## Examples

- `strs = ["10", "0001", "111001", "1", "0"]`, `m = 5`, `n = 3` -> `4`
- `strs = ["10", "0", "1"]`, `m = 1`, `n = 1` -> `2`

## Constraints

- `1 <= strs.length <= 600`
- `1 <= strs[i].length <= 100`
- `strs[i]` consists only of `'0'` and `'1'`
- `1 <= m, n <= 100`
