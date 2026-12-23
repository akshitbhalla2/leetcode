# Last updated: 12/4/2026, 11:59:46 PM
class Solution:
    def trap(self, height: list[int]) -> int:

        # # Approach 1: Prefix and suffix maxima
        # # Time: O(n)
        # # Space: O(n)
        # # Observation:
        # # water[i] = max(min(lmax[i], rmax[i]) - height[i], 0)

        # n = len(height)

        # if n < 3:
        #     return 0

        # lmax = [0] * n
        # rmax = [0] * n

        # lmax[0] = height[0]
        # for i in range(1, n):
        #     lmax[i] = max(lmax[i - 1], height[i])

        # rmax[n - 1] = height[n - 1]
        # for i in range(n-2, -1, -1):
        #     rmax[i] = max(rmax[i + 1], height[i])

        # water = 0
        # for i in range(n):
        #     water += min(lmax[i], rmax[i]) - height[i]

        # return water

        # Approach 2: Two pointers
        # Time: O(n)
        # Space: O(1)
        left, right = 0, len(height) - 1
        lmax = rmax = 0
        water = 0

        while left < right:
            if height[left] < height[right]:
                lmax = max(lmax, height[left])
                water += lmax - height[left]
                left += 1
            else:
                rmax = max(rmax, height[right])
                water += rmax - height[right]
                right -= 1

        return water
