# Last updated: 12/22/2026, 4:13:22 PM
from collections import defaultdict, deque


class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: list[list[int]], queries: list[list[int]]) -> list[bool]:

        # Approach 1: Topological order with prerequisite-set propagation
        # Time: O(V + E + V * E + Q)
        # Space: O(V^2 + E), excluding the returned query results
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

        edges = [(u, v) for u, v in prerequisites]
        order = topologicalSort(numCourses, edges)

        graph = defaultdict(list)
        for u, v in edges:
            graph[u].append(v)

        prereqs = [set() for _ in range(numCourses)]

        for u in order:
            for v in graph[u]:
                prereqs[v].add(u)
                prereqs[v].update(prereqs[u])

        return [u in prereqs[v] for u, v in queries]
