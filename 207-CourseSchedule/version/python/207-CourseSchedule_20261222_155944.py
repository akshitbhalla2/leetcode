# Last updated: 12/22/2026, 3:59:44 PM
1from collections import defaultdict, deque
2
3class Solution:
4    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
5
6        def topologicalSort(n, edges):
7            # BFS - Kahn's Algorithm
8
9            graph = defaultdict(list)
10            indegree = {i: 0 for i in range(n)}
11
12            for u, v in edges:
13                graph[u].append(v)
14                indegree[v] += 1
15
16            queue = deque(u for u in indegree if indegree[u] == 0)
17            order = []
18
19            while queue:
20                u = queue.popleft()
21                order.append(u)
22
23                for v in graph[u]:
24                    indegree[v] -= 1
25
26                    if indegree[v] == 0:
27                        queue.append(v)
28
29            return order if len(order) == n else []
30
31        edges = [(b, a) for a, b in prerequisites]
32        return len(topologicalSort(numCourses, edges)) == numCourses