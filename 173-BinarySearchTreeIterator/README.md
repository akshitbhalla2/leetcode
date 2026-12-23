# 173. Binary Search Tree Iterator

**Difficulty:** Medium<br>
**NeetCode course:** Advanced — Iterative DFS<br>
[View on LeetCode](https://leetcode.com/problems/binary-search-tree-iterator/)

---

Implement `BSTIterator` for the in-order traversal of a binary search tree:

- `BSTIterator(root)` initializes the iterator with its pointer before the
  smallest value.
- `next()` advances the pointer and returns the next value.
- `hasNext()` returns whether another value remains.

You may assume `next()` is called only when a next value exists.

**Example:**

![Binary search tree with root 7](https://assets.leetcode.com/uploads/2018/12/25/bst-tree.png)

```
Input: ["BSTIterator", "next", "next", "hasNext", "next", "hasNext",
        "next", "hasNext", "next", "hasNext"]
       [[[7,3,15,null,null,9,20]], [], [], [], [], [], [], [], [], []]
Output: [null, 3, 7, true, 9, true, 15, true, 20, false]
```

**Constraints:**

- The number of nodes is in the range `[1, 10^5]`.
- `0 <= Node.val <= 10^6`
- At most `10^5` calls will be made to `hasNext` and `next`.

**Follow-up:** Implement `next()` and `hasNext()` in average `O(1)` time using
`O(h)` memory, where `h` is the tree height.
