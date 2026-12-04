# Last updated: 12/4/2026, 2:38:20 AM
1class Solution:
2    def isPalindrome(self, s: str) -> bool:
3
4        s = s.lower()
5        s = ''.join(char for char in s if char.isalnum())
6
7        left, right = 0, len(s) - 1
8
9        while left <= right:
10            if s[left] != s[right]:
11                return False
12            left += 1
13            right -= 1
14        
15        return True
16        