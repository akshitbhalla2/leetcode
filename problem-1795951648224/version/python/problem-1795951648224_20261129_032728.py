# Last updated: 11/29/2026, 3:27:28 AM
1class Solution:
2    def isAnagram(self, s: str, t: str) -> bool:
3
4        if len(s) != len(t):
5            return False
6
7        count = {}
8        
9        for c in s:
10            count[c] = count.get(c, 0) + 1
11
12        for c in t:
13            count[c] = count.get(c, 0) - 1
14
15        return all(count[c] == 0 for c in count)