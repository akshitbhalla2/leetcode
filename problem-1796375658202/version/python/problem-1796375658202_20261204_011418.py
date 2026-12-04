# Last updated: 12/4/2026, 1:14:18 AM
1class Solution:
2    def characterReplacement(self, s: str, k: int) -> int:
3
4        max_length = 0
5        left = 0
6        freq = {}
7
8        for right, char in enumerate(s):
9            freq[char] = 1 + freq.get(char, 0)
10
11            while (right - left + 1) - max(freq.values()) > k:
12                freq[s[left]] -= 1
13                left += 1
14
15            max_length = max(max_length, right - left + 1)
16
17        return max_length
18
19
20
21        