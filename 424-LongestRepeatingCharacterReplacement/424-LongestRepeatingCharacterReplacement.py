# Last updated: 12/4/2026, 1:14:18 AM

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        # Approach 1: Sliding window with a historical maximum frequency
        # Time: O(n) average
        # Space: O(sigma), where sigma is the number of distinct characters;
        # O(1) for uppercase English letters (at most 26).
        # The maximum may be stale after shrinking, but it suffices for the length.
        max_length = 0
        max_frequency = 0
        left = 0
        freq = {}

        for right, char in enumerate(s):
            freq[char] = 1 + freq.get(char, 0)
            max_frequency = max(max_frequency, freq[char])

            while (right - left + 1) - max_frequency > k:
                freq[s[left]] -= 1
                left += 1

            max_length = max(max_length, right - left + 1)

        return max_length