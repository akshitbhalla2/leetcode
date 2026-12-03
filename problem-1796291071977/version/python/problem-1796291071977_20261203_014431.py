# Last updated: 12/3/2026, 1:44:31 AM
1class Solution:
2    def maxSubArray(self, nums: list[int]) -> int:
3
4        # Observation:
5        # At the end of every window, we have two options:
6        # 1) Either include that number in the previous window
7        # 2) Or start a new window at that number
8        # We want whatever gives us maximum sum.
9        # (including a negative number to an existing window will always bring down the current sum so a new window never starts there)
10        # Therefore, dp[i] = max(nums[i], dp[i - 1] + nums[i]) with base case dp[0] = nums[0]
11
12        current = maximum = nums[0]
13        for num in nums[1:]:
14            current = max(num, current + num)
15            maximum = max(maximum, current)
16
17        return maximum
18
19        # current = maximum = nums[0]
20
21        # start = best_start = best_end = 0
22
23        # for i in range(1, len(nums)):
24        #     if nums[i] > current + nums[i]:
25        #         current = nums[i]
26        #         start = i
27        #     else:
28        #         current += nums[i]
29
30        #     if current > maximum:
31        #         maximum = current
32        #         best_start = start
33        #         best_end = i
34
35        # return nums[best_start:best_end + 1]
36
37
38        def dfs(left, right):
39            if left == right:
40                return nums[left]
41
42            mid = (left + right) // 2
43
44            left_max = dfs(left, mid)
45            right_max = dfs(mid + 1, right)
46
47            # Maximum suffix of left half
48            curr = 0
49            left_suffix = float('-inf')
50            for i in range(mid, left - 1, -1):
51                curr += nums[i]
52                left_suffix = max(left_suffix, curr)
53
54            # Maximum prefix of right half
55            curr = 0
56            right_prefix = float('-inf')
57            for i in range(mid + 1, right + 1):
58                curr += nums[i]
59                right_prefix = max(right_prefix, curr)
60
61            return max(left_max, right_max, left_suffix + right_prefix)
62
63        return dfs(0, len(nums) - 1)
64
65
66        