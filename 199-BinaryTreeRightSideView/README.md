# 199. Binary Tree Right Side View

**Difficulty:** Medium<br>
**NeetCode course:** Basic — BFS<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/binary-tree-right-side-view/)

---

Return the values visible when viewing a binary tree from the right, ordered
from top to bottom.

**Example 1:**

![Binary tree and its right-side view](https://assets.leetcode.com/uploads/2024/11/24/tmpd5jn43fs-1.png)

```
Input: root = [1,2,3,null,5,null,4]
Output: [1,3,4]
```

**Example 2:**

![Binary tree with four nodes visible from the right](https://assets.leetcode.com/uploads/2024/11/24/tmpkpe40xeh-1.png)

```
Input: root = [1,2,3,4,null,null,null,5]
Output: [1,3,4,5]
```

**Example 3:**

```
Input: root = [1,null,3]
Output: [1,3]
```

**Example 4:**

```
Input: root = []
Output: []
```

**Constraints:**

- `0 <= number of nodes <= 100`
- `-100 <= Node.val <= 100`
