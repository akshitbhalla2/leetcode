# 110. Balanced Binary Tree

**Difficulty:** Easy<br>
**NeetCode course:** Basic — DFS<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/balanced-binary-tree/)

---

Determine whether a binary tree is height-balanced: at every node, the heights
of its left and right subtrees differ by at most one.

**Example 1:**

![A height-balanced binary tree](https://assets.leetcode.com/uploads/2020/10/06/balance_1.jpg)

```
Input: root = [3,9,20,null,null,15,7]
Output: true
```

**Example 2:**

![A binary tree that is not height-balanced](https://assets.leetcode.com/uploads/2020/10/06/balance_2.jpg)

```
Input: root = [1,2,2,3,3,null,null,4,4]
Output: false
```

**Example 3:**

```
Input: root = []
Output: true
```

**Constraints:**

- The number of nodes is in `[0, 5000]`.
- `-10^4 <= Node.val <= 10^4`
