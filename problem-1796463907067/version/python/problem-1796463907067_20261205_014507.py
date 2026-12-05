# Last updated: 12/5/2026, 1:45:07 AM
1class Solution:
2    def productExceptSelf(self, nums: list[int]) -> list[int]:
3
4        n = len(nums)
5        answer = [1] * n
6
7        prefix = 1
8        for i in range(n):
9            answer[i] = prefix
10            prefix *= nums[i]
11
12        suffix = 1
13        for i in range(n - 1, -1, -1):
14            answer[i] *= suffix
15            suffix *= nums[i]
16
17        return answer  