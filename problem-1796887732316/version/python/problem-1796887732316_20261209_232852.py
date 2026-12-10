# Last updated: 12/9/2026, 11:28:52 PM
1class Solution:
2    def letterCombinations(self, digits: str) -> list[str]:
3
4        if not digits:
5            return []
6
7        phone = {
8            "2": "abc",
9            "3": "def",
10            "4": "ghi",
11            "5": "jkl",
12            "6": "mno",
13            "7": "pqrs",
14            "8": "tuv",
15            "9": "wxyz"
16        }
17
18        result = []
19        subset = []
20
21        def dfs(i):
22            if i == len(digits):
23                result.append("".join(subset))
24                return
25        
26            for char in phone[digits[i]]:
27                subset.append(char)
28                dfs(i + 1)
29                subset.pop()
30
31        dfs(0)
32        return result
33
34        