# 141. Linked List Cycle

**Difficulty:** Easy<br>
**NeetCode course:** Advanced — Fast and Slow Pointers<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/linked-list-cycle/)

---

Given the head of a linked list, determine whether the list contains a cycle.
Return `True` if there is a cycle and `False` otherwise.

**Example 1:**

```
Input: head = [3,2,0,-4], pos = 1
Output: true
```

**Example 2:**

```
Input: head = [1,2], pos = 0
Output: true
```

**Example 3:**

```
Input: head = [1], pos = -1
Output: false
```

**Constraints:**

- The number of nodes is in the range `[0, 10^4]`.
- `-10^5 <= Node.val <= 10^5`
- `pos` is `-1` or a valid index in the linked list.
