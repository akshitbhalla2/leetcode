# Last updated: 12/3/2026, 10:43:11 PM
1class Solution:
2    def lengthOfLongestSubstring(self, s: str) -> int:
3
4        max_length = 0
5        left = 0
6        index = {}
7
8        for right, char in enumerate(s):
9            if (char in index) and (index[char] >= left):
10                left = index[char] + 1 
11
12            index[char] = right
13            max_length = max(max_length, right - left + 1)
14        
15        return max_length
16                 
17             
18