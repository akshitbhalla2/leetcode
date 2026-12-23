# 102. Binary Tree Level Order Traversal

**Difficulty:** Medium<br>
**NeetCode course:** Basic — BFS<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/binary-tree-level-order-traversal/)

---

Return the values of a binary tree grouped by depth, from left to right.

**Example 1:**

![Binary tree with root 3, children 9 and 20, and grandchildren 15 and 7](https://assets.leetcode.com/uploads/2021/02/19/tree1.jpg)

```
Input: root = [3,9,20,null,null,15,7]
Output: [[3],[9,20],[15,7]]
```

**Example 2:**

```
Input: root = [1]
Output: [[1]]
```

**Example 3:**

```
Input: root = []
Output: []
```

**Constraints:**

- `0 <= number of nodes <= 2000`
- `-1000 <= Node.val <= 1000`
