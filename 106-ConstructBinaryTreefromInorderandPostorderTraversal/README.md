# 106. Construct Binary Tree from Inorder and Postorder Traversal

**Difficulty:** Medium<br>
**NeetCode course:** Basic — DFS<br>
[View on LeetCode](https://leetcode.com/problems/construct-binary-tree-from-inorder-and-postorder-traversal/)

---

Reconstruct a binary tree from its inorder and postorder traversals. The input
values are unique and both traversals describe the same tree.

**Example 1:**

![Binary tree reconstructed from inorder and postorder traversals](https://assets.leetcode.com/uploads/2021/02/19/tree.jpg)

```
Input: inorder = [9,3,15,20,7], postorder = [9,15,7,20,3]
Output: [3,9,20,null,null,15,7]
```

**Example 2:**

```
Input: inorder = [-1], postorder = [-1]
Output: [-1]
```

**Constraints:**

- `1 <= inorder.length <= 3000`
- `postorder.length == inorder.length`
- Values are unique and in `[-3000, 3000]`.
