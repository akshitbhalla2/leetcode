# Last updated: 12/11/2026, 10:23:35 PM
1class Solution:
2    def minDistance(self, word1: str, word2: str) -> int:
3
4        insert_cost = 1
5        delete_cost = 1
6        replace_cost = 1
7
8        memo = {}
9
10        def dfs(i, j):
11
12            if i == len(word1):
13                return (len(word2) - j) * insert_cost
14            
15            if j == len(word2):
16                return (len(word1) - i) * delete_cost
17
18            if (i, j) in memo:
19                return memo[(i, j)]
20
21            if word1[i] == word2[j]:
22                memo[(i, j)] = dfs(i + 1, j + 1)
23            else:
24                insert = insert_cost + dfs(i, j + 1)
25                delete = delete_cost + dfs(i + 1, j)
26                replace = replace_cost + dfs(i + 1, j + 1)
27
28                memo[(i, j)] = min(insert, delete, replace)
29
30            return memo[(i, j)]
31
32        return dfs(0, 0)
33
34        