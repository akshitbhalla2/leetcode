# Last updated: 12/3/2026, 6:40:38 PM
class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:

        total = sum(arr[:k])
        count = int(total >= k * threshold)

        for i in range(k, len(arr)):
            total = total + arr[i] - arr[i - k]
            if total >= k * threshold:
                count += 1

        return count
