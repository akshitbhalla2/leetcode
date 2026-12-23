# 983. Minimum Cost For Tickets

**Difficulty:** Medium<br>
**NeetCode course:** Advanced — Unbounded Knapsack<br>
[View on LeetCode](https://leetcode.com/problems/minimum-cost-for-tickets/)

---

Given a list of travel days and the costs of 1-day, 7-day, and 30-day passes, return the minimum cost to cover every travel day.

## Examples

- `days = [1, 4, 6, 7, 8, 20]`, `costs = [2, 7, 15]` -> `11`
- `days = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 30, 31]`, `costs = [2, 7, 15]` -> `17`

## Constraints

- `1 <= days.length <= 365`
- `1 <= days[i] <= 365`
- `days` is strictly increasing
- `costs.length == 3`
- `1 <= costs[i] <= 1000`
