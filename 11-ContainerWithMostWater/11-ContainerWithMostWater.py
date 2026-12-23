# Last updated: 12/23/2026, 1:47:01 AM
class Solution:
    def maxArea(self, height: List[int]) -> int:

        # Approach 1: Two pointers
        # Time: O(n)
        # Space: O(1)
        size = len(height)

        max_area = 0
        left = 0
        right = size-1

        while left < right:
            area = min(height[left], height[right]) * (right - left)
            max_area = max(area, max_area) 

            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return max_area

        