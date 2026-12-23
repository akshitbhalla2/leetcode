# 17. Letter Combinations of a Phone Number

**Difficulty:** Medium<br>
**NeetCode course:** Advanced — Combinations<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/letter-combinations-of-a-phone-number/)

---

Given a string containing digits from `2` to `9`, return all possible letter
combinations that the number could represent. Return the answer in any order.
An empty digit string returns an empty list.

![Telephone keypad showing the letters for each digit](https://assets.leetcode.com/uploads/2022/03/15/1200px-telephone-keypad2svg.png)

**Example 1:**

```
Input: digits = "23"
Output: ["ad","ae","af","bd","be","bf","cd","ce","cf"]
```

**Example 2:**

```
Input: digits = ""
Output: []
```

**Example 3:**

```
Input: digits = "2"
Output: ["a","b","c"]
```

**Constraints:**

- `0 <= digits.length <= 4`
- `digits[i]` is a digit in the range `['2', '9']`.
