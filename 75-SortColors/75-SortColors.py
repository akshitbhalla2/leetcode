# Last updated: 1/1/2027, 12:45:10 PM
class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        # # Approach 1: Dutch national flag algorithm
        # # Time: O(n)
        # # Space: O(1)
        # cr = 0
        # lt = 0
        # rt = len(nums) - 1
        #
        # while cr <= rt:
        #     if nums[cr] == 0:
        #         nums[lt], nums[cr] = nums[cr], nums[lt]
        #         lt += 1
        #         cr += 1
        #     elif nums[cr] == 1:
        #         cr += 1
        #     else:
        #         nums[cr], nums[rt] = nums[rt], nums[cr]
        #         rt -= 1

        # Approach 2: Bucket sort (counting sort)
        # Time: O(n)
        # Space: O(1), since there are at most three colors
        count = [0] * (max(nums) + 1)

        for num in nums:
            count[num] += 1

        i = 0
        for num, freq in enumerate(count):
            for _ in range(freq):
                nums[i] = num
                i += 1
