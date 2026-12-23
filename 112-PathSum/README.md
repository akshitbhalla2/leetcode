# 112. Path Sum

**Difficulty:** Easy<br>
**NeetCode course:** Basic — Tree Maze<br>
[View on LeetCode](https://leetcode.com/problems/path-sum/)

---

Determine whether the tree contains a root-to-leaf path whose node values sum
to `targetSum`. A leaf has no children.

**Example 1:**

![A binary tree with a root-to-leaf path summing to 22](https://assets.leetcode.com/uploads/2021/01/18/pathsum1.jpg)

```
Input: root = [5,4,8,11,null,13,4,7,2,null,null,null,1], targetSum = 22
Output: true
```

**Example 2:**

![A binary tree with root 1 and children 2 and 3](https://assets.leetcode.com/uploads/2021/01/18/pathsum2.jpg)

```
Input: root = [1,2,3], targetSum = 5
Output: false
```

**Example 3:**

```
Input: root = [], targetSum = 0
Output: false
```

**Constraints:**

- `0 <= number of nodes <= 5000`
- `-1000 <= Node.val <= 1000`
- `-1000 <= targetSum <= 1000`
