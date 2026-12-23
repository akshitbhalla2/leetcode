# 1049. Last Stone Weight II

**Difficulty:** Medium<br>
**NeetCode course:** Advanced — 0/1 Knapsack<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/last-stone-weight-ii/)

---

Given a set of stones with positive integer weights, repeatedly choose two stones and smash them together. If their weights are equal, both are destroyed; otherwise, the lighter stone is destroyed and the heavier stone's weight is reduced by the lighter stone's weight. Return the smallest possible weight of the last remaining stone, or `0` if no stones remain.

## Examples

- `stones = [2, 7, 4, 1, 8, 1]` -> `1`
- `stones = [31, 26, 33, 21, 40]` -> `5`
- `stones = [1, 2]` -> `1`

## Constraints

- `1 <= stones.length <= 30`
- `1 <= stones[i] <= 100`
