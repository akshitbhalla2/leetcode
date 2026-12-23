# Last updated: 12/3/2026, 10:43:11 PM
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        # Approach 1: Sliding window with last-seen indices
        # Time: O(n)
        # Space: O(min(n, alphabet size))
        max_length = 0
        left = 0

        index = {}
        for right, char in enumerate(s):
            if (char in index) and (index[char] >= left):
                left = index[char] + 1

            index[char] = right
            max_length = max(max_length, right - left + 1)

        return max_length