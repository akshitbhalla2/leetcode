# 1462. Course Schedule IV

**Difficulty:** Medium<br>
**NeetCode course:** Advanced — Topological Sort<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/course-schedule-iv/)

---

Given course prerequisites and queries, determine whether each queried course is a prerequisite of another course.

The solution uses topological sorting to propagate prerequisite sets through the course graph.

**Example 1:**

![Two courses connected by a prerequisite](https://assets.leetcode.com/uploads/2021/05/01/courses4-1-graph.jpg)

```
Input: numCourses = 2, prerequisites = [[1,0]], queries = [[0,1],[1,0]]
Output: [false,true]
```

**Example 2:**

![Three courses connected by prerequisites](https://assets.leetcode.com/uploads/2021/05/01/courses4-3-graph.jpg)

```
Input: numCourses = 3, prerequisites = [[1,2],[1,0],[2,0]], queries = [[1,0],[1,2]]
Output: [true,true]
```
