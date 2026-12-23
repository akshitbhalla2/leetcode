# Last updated: 12/9/2026, 12:39:56 AM
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))

    # A deep parent chain can make recursion depth O(n) before path compression.
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        px, py = self.find(x), self.find(y)

        if px == py:
            return False

        self.parent[px] = py
        return True


class Solution:
    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:

        # Approach 1: Union-Find to group accounts by shared email
        # Time: O(T log A + T log T), where T is the number of emails and A the accounts
        # Space: O(T + A)
        uf = UnionFind(len(accounts))
        emailToAccount = {}

        for i, account in enumerate(accounts):
            for e in account[1:]:
                if e in emailToAccount:
                    uf.union(i, emailToAccount[e])
                else:
                    emailToAccount[e] = i

        emailGroup = {}

        for email, i in emailToAccount.items():
            leader = uf.find(i)

            if leader not in emailGroup:
                emailGroup[leader] = []

            emailGroup[leader].append(email)

        result = []

        for i, emails in emailGroup.items():
            name = accounts[i][0]
            result.append([name] + sorted(emails))

        return result
