# Last updated: 11/15/2026, 6:55:36 PM
class Solution:
    def isValid(self, s: str) -> bool:
        # Approach 1: Stack with a closing-to-opening map
        # Time: O(n)
        # Space: O(n)
        stack = []
        pairs = {"}":"{", ")": "(", "]": "["}
        for b in s:
            if b == "{" or b == "(" or b == "[":
                stack.append(b)
            else:
                if stack:
                    if stack[-1] == pairs[b]:
                        stack.pop()
                    else:
                        return False
                else:
                    return False

        if stack:
            return False

        return True
