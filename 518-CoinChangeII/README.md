# 518. Coin Change II

**Difficulty:** Medium<br>
**NeetCode course:** Advanced — Unbounded Knapsack<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/coin-change-ii/)

---

Given an integer `amount` and an array of coin denominations `coins`, return the number of combinations that make up `amount`. There is an unlimited supply of each coin, and combinations that differ only in order count as the same combination.

## Examples

- `amount = 5`, `coins = [1, 2, 5]` -> `4`
- `amount = 3`, `coins = [2]` -> `0`
- `amount = 10`, `coins = [10]` -> `1`

## Constraints

- `1 <= coins.length <= 300`
- `1 <= coins[i] <= 5000`
- All values in `coins` are unique
- `0 <= amount <= 5000`
