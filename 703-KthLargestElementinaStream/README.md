# 703. Kth Largest Element in a Stream

**Difficulty:** Easy<br>
**NeetCode course:** Basic — Push and Pop<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/kth-largest-element-in-a-stream/)

---

Implement `KthLargest` to track the kth largest value as numbers are added
to a stream. The constructor receives `k` and the initial numbers; `add(val)`
inserts a value and returns the kth largest value so far.

**Example 1:**

```
Input:
["KthLargest", "add", "add", "add", "add", "add"]
[[3, [4, 5, 8, 2]], [3], [5], [10], [9], [4]]
Output: [null, 4, 5, 5, 8, 8]
```

**Example 2:**

```
Input:
["KthLargest", "add", "add", "add", "add"]
[[1, []], [-3], [-2], [-4], [0]]
Output: [null, -3, -2, -2, 0]
```

**Constraints:**

- `1 <= k <= 10^4`
- `0 <= nums.length <= 10^4`
- `-10^4 <= nums[i], val <= 10^4`
- At most `10^4` calls will be made to `add`.
- At least `k` values will be present when the kth largest value is queried.
