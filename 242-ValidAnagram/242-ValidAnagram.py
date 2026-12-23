# Last updated: 11/29/2026, 3:27:28 AM
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        # Approach 1: Character-frequency map
        # Time: O(n + m)
        # Space: O(n + m)
        if len(s) != len(t):
            return False

        count = {}

        for c in s:
            count[c] = count.get(c, 0) + 1

        for c in t:
            count[c] = count.get(c, 0) - 1

        return all(count[c] == 0 for c in count)