# Last updated: 12/9/2026, 12:39:56 AM
1class UnionFind:
2    def __init__(self, n):
3        self.parent = list(range(n))
4
5    def find(self, x):
6        if self.parent[x] != x:
7            self.parent[x] = self.find(self.parent[x])
8        return self.parent[x]
9
10    def union(self, x, y):
11        px, py = self.find(x), self.find(y)
12
13        if px == py:
14            return False
15
16        self.parent[px] = py
17        return True
18
19
20class Solution:
21    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:
22
23        uf = UnionFind(len(accounts))
24        emailToAccount = {}
25
26        for i, account in enumerate(accounts):
27            for e in account[1:]:
28                if e in emailToAccount:
29                    uf.union(i, emailToAccount[e])
30                else:
31                    emailToAccount[e] = i
32
33        emailGroup = {}
34
35        for email, i in emailToAccount.items():
36            leader = uf.find(i)
37
38            if leader not in emailGroup:
39                emailGroup[leader] = []
40
41            emailGroup[leader].append(email)
42
43        result = []
44
45        for i, emails in emailGroup.items():
46            name = accounts[i][0]
47            result.append([name] + sorted(emails))
48
49        return result