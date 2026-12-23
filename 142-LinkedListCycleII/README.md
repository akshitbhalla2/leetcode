# 142. Linked List Cycle II

**Difficulty:** Medium<br>
**NeetCode course:** Advanced — Fast and Slow Pointers<br>
[View on LeetCode](https://leetcode.com/problems/linked-list-cycle-ii/)

---

Given the head of a linked list, return the node where a cycle begins, or `None` if the list has no cycle.

The solution uses Floyd's slow/fast pointer algorithm.

In the examples, `pos` is the index of the node connected to the tail, or `-1` if there is no cycle; it is not passed to the function.

**Example 1:**

![A linked list whose tail connects to the node at index 1](https://assets.leetcode.com/uploads/2018/12/07/circularlinkedlist.png)

```
Input: head = [3,2,0,-4], pos = 1
Output: node at index 1
```

**Example 2:**

![A two-node linked list whose tail connects to its head](https://assets.leetcode.com/uploads/2018/12/07/circularlinkedlist_test2.png)

```
Input: head = [1,2], pos = 0
Output: node at index 0
```

**Example 3:**

![A one-node linked list without a cycle](https://assets.leetcode.com/uploads/2018/12/07/circularlinkedlist_test3.png)

```
Input: head = [1], pos = -1
Output: null
```
