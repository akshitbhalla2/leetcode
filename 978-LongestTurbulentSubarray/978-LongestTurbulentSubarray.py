# Last updated: 12/4/2026, 2:34:27 AM
class Solution:
    def maxTurbulenceSize(self, arr: list[int]) -> int:

        max_length = 1
        left = 0
        prev = 0

        for right in range(len(arr)):

            curr = (arr[right] > arr[right - 1]) - (arr[right] < arr[right - 1])

            if curr == 0:
                left = right
            elif curr == prev:
                left = right - 1

            prev = curr
            max_length = max(max_length, right - left + 1)

        return max_length
