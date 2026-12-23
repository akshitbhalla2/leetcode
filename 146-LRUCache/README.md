# 146. LRU Cache

**Difficulty:** Medium<br>
**NeetCode course:** Basic — Hash Usage<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/lru-cache/)

---

Implement a least-recently-used cache with `get` and `put` operations that run in average `O(1)` time.

The solution uses `OrderedDict` to track and update recency.
