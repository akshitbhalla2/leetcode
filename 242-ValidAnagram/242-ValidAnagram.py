# Last updated: 11/29/2026, 3:27:28 AM
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        # Approach 1: Character-frequency map
        # Time: O(n + m) average
        # Space: O(d), where d is the number of distinct characters in s and t;
        # O(1) for lowercase English letters (at most 26).
        if len(s) != len(t):
            return False

        count = {}

        for c in s:
            count[c] = count.get(c, 0) + 1

        for c in t:
            count[c] = count.get(c, 0) - 1

        return all(count[c] == 0 for c in count)