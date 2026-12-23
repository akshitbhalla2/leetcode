# Last updated: 12/22/2026, 4:09:33 PM
from collections import defaultdict, deque


class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:

        def topologicalSort(n, edges):
            # BFS - Kahn's Algorithm

            graph = defaultdict(list)
            indegree = {i: 0 for i in range(n)}

            for u, v in edges:
                graph[u].append(v)
                indegree[v] += 1

            queue = deque(u for u in indegree if indegree[u] == 0)
            order = []

            while queue:
                u = queue.popleft()
                order.append(u)

                for v in graph[u]:
                    indegree[v] -= 1

                    if indegree[v] == 0:
                        queue.append(v)

            return order if len(order) == n else []

        edges = [(b, a) for a, b in prerequisites]
        return topologicalSort(numCourses, edges)
