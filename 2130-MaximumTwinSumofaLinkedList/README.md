# 2130. Maximum Twin Sum of a Linked List

**Difficulty:** Medium<br>
**NeetCode course:** Advanced — Fast and Slow Pointers<br>
[View on LeetCode](https://leetcode.com/problems/maximum-twin-sum-of-a-linked-list/)

---

In a linked list of even length, each node in the first half is paired with
its corresponding node in the second half in reverse order. Return the
maximum sum of any such pair.

**Example 1:**

![A linked list with twin pairs summing to six](https://assets.leetcode.com/uploads/2021/12/03/eg1drawio.png)

```
Input: head = [5,4,2,1]
Output: 6
```

**Example 2:**

![A linked list whose maximum twin sum is seven](https://assets.leetcode.com/uploads/2021/12/03/eg2drawio.png)

```
Input: head = [4,2,2,3]
Output: 7
```

**Example 3:**

![A two-node linked list and its twin sum](https://assets.leetcode.com/uploads/2021/12/03/eg3drawio.png)

```
Input: head = [1,100000]
Output: 100001
```

**Constraints:**

- The number of nodes is even and in the range `[2, 10^5]`.
- `1 <= Node.val <= 10^5`
