# Last updated: 12/9/2026, 11:28:52 PM
class Solution:
    def letterCombinations(self, digits: str) -> list[str]:

        # Approach 1: Backtracking
        # Time: O(4^d * d), where d is the number of digits
        # Space: O(4^d * d) including results; O(d) auxiliary recursion space
        if not digits:
            return []

        phone = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }

        result = []
        subset = []

        def dfs(i):
            if i == len(digits):
                result.append("".join(subset))
                return

            for char in phone[digits[i]]:
                subset.append(char)
                dfs(i + 1)
                subset.pop()

        dfs(0)
        return result
