# Last updated: 12/12/2026, 12:15:35 AM
class Solution:
    def minDistance(self, word1: str, word2: str) -> int:

        insert_cost = 1
        delete_cost = 1
        replace_cost = 1

        # # Memoization
        # memo = {}

        # def dfs(i, j):

        #     if i == len(word1):
        #         return (len(word2) - j) * insert_cost

        #     if j == len(word2):
        #         return (len(word1) - i) * delete_cost

        #     if (i, j) in memo:
        #         return memo[(i, j)]

        #     if word1[i] == word2[j]:
        #         memo[(i, j)] = dfs(i + 1, j + 1)
        #     else:
        #         insert = insert_cost + dfs(i, j + 1)
        #         delete = delete_cost + dfs(i + 1, j)
        #         replace = replace_cost + dfs(i + 1, j + 1)

        #         memo[(i, j)] = min(insert, delete, replace)

        #     return memo[(i, j)]

        # return dfs(0, 0)

        # Tabulation
        m, n = len(word1), len(word2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]

        for i in range(m + 1):
            dp[i][n] = (m - i) * delete_cost

        for j in range(n + 1):
            dp[m][j] = (n - j) * insert_cost

        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                if word1[i] == word2[j]:
                    dp[i][j] = dp[i + 1][j + 1]
                else:
                    insert = insert_cost + dp[i][j + 1]
                    delete = delete_cost + dp[i + 1][j]
                    replace = replace_cost + dp[i + 1][j + 1]

                    dp[i][j] = min(insert, delete, replace)

        return dp[0][0]
