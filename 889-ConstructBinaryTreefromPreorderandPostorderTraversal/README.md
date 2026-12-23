# 889. Construct Binary Tree from Preorder and Postorder Traversal

**Difficulty:** Medium<br>
**NeetCode course:** Basic — DFS<br>
[View on LeetCode](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-postorder-traversal/)

---

Reconstruct a binary tree from its preorder and postorder traversals. If more
than one tree fits the traversals, any valid tree may be returned.

**Example 1:**

![Binary tree reconstructed from preorder and postorder traversals](https://assets.leetcode.com/uploads/2021/07/24/lc-prepost.jpg)

```
Input: preorder = [1,2,4,5,3,6,7], postorder = [4,5,2,6,7,3,1]
Output: [1,2,3,4,5,6,7]
```

**Example 2:**

```
Input: preorder = [1], postorder = [1]
Output: [1]
```

**Constraints:**

- `1 <= preorder.length <= 30`
- Values are unique and in `[1, preorder.length]`.
- `postorder.length == preorder.length`.
