# Last updated: 12/4/2026, 1:14:18 AM

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        # Approach 1: Sliding window with character frequencies
        # Time: O(n * sigma), where sigma is the number of distinct characters
        # Space: O(sigma)
        max_length = 0
        left = 0
        freq = {}

        for right, char in enumerate(s):
            freq[char] = 1 + freq.get(char, 0)

            while (right - left + 1) - max(freq.values()) > k:
                freq[s[left]] -= 1
                left += 1

            max_length = max(max_length, right - left + 1)

        return max_length