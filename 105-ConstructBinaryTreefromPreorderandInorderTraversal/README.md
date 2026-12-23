# 105. Construct Binary Tree from Preorder and Inorder Traversal

**Difficulty:** Medium<br>
**NeetCode course:** Basic — DFS<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/)

---

Reconstruct a binary tree from its preorder and inorder traversals. The input
values are unique and both traversals describe the same tree.

**Example 1:**

![Binary tree reconstructed from preorder and inorder traversals](https://assets.leetcode.com/uploads/2021/02/19/tree.jpg)

```
Input: preorder = [3,9,20,15,7], inorder = [9,3,15,20,7]
Output: [3,9,20,null,null,15,7]
```

**Example 2:**

```
Input: preorder = [-1], inorder = [-1]
Output: [-1]
```

**Constraints:**

- `1 <= preorder.length <= 3000`
- `inorder.length == preorder.length`
- Values are unique and in `[-3000, 3000]`.
