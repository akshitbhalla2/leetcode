# Last updated: 1/1/2027, 12:45:10 PM
1class Solution:
2    def sortColors(self, nums: list[int]) -> None:
3        """
4        Do not return anything, modify nums in-place instead.
5        """
6
7        # # Aproach 1: Dutch National Flag Algorithm        
8        # cr = 0
9        # lt = 0
10        # rt = len(nums) - 1
11
12        # while cr <= rt:
13        #     if nums[cr] == 0:
14        #         nums[lt], nums[cr] = nums[cr], nums[lt]
15        #         lt += 1
16        #         cr += 1
17        #     elif nums[cr] == 1:
18        #         cr += 1
19        #     else:
20        #         nums[cr], nums[rt] = nums[rt], nums[cr]
21        #         rt -= 1
22
23        # Approach 2: Bucket Sort (Counting Sort)
24        count = [0] * (max(nums) + 1)
25
26        for num in nums:
27            count[num] += 1
28
29        i = 0
30        for num, freq in enumerate(count):
31            for _ in range(freq):
32                nums[i] = num
33                i += 1
34
35        return nums