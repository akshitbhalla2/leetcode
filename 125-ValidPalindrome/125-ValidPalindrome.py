# Last updated: 12/4/2026, 2:38:20 AM
class Solution:
    def isPalindrome(self, s: str) -> bool:

        s = s.lower()
        s = ''.join(char for char in s if char.isalnum())

        left, right = 0, len(s) - 1

        while left <= right:
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1

        return True