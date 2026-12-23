# Last updated: 11/15/2026, 6:55:36 PM
class Solution:
    def isValid(self, s: str) -> bool:
        # Approach 1: Stack with a closing-to-opening map
        # Time: O(n)
        # Space: O(n)
        stack = []
        pairs = {"}":"{", ")": "(", "]": "["}
        for b in s:
            if b not in pairs:
                stack.append(b)
            elif not stack or stack.pop() != pairs[b]:
                return False

        return not stack
