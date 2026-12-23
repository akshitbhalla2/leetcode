# 1046. Last Stone Weight

**Difficulty:** Easy<br>
**NeetCode course:** Basic — Heapify<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/last-stone-weight/)

---

Repeatedly smash the two heaviest stones. Equal weights destroy both stones;
otherwise, the lighter stone is destroyed and the heavier stone is replaced
with their weight difference. Return the final stone's weight, or `0` if none
remain.

**Example 1:**

```
Input: stones = [2,7,4,1,8,1]
Output: 1
```

**Example 2:**

```
Input: stones = [1]
Output: 1
```

**Constraints:**

- `1 <= stones.length <= 30`
- `1 <= stones[i] <= 1000`
