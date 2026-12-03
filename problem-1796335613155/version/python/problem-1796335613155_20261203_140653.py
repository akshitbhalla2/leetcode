# Last updated: 12/3/2026, 2:06:53 PM
1class Solution:
2    def maxSubarraySumCircular(self, nums: list[int]) -> int:
3
4        # Circular array property:
5        # next element of nums[i] is nums[(i + 1) % n] 
6        # previous element of nums[i] is nums[(i - 1 + n) % n]
7        
8        # Observations:
9        # Either the solution array will wrap or it  will not wrap.
10        # If it doesn't wrap then the max-subarray will be in the regular array. 
11        # It it wraps then the min-subarray will be in the regular array. 
12
13        cur_max = maximum = nums[0]
14        cur_min = minimum = nums[0]
15        total = nums[0]
16
17        for num in nums[1:]:
18            cur_max = max(num, cur_max + num)
19            maximum = max(maximum, cur_max)
20
21            cur_min = min(num, cur_min + num)
22            minimum = min(minimum, cur_min)
23
24            total += num
25
26        if maximum < 0:
27            return maximum
28
29        return max(maximum, total - minimum)
30
31        
32
33
34