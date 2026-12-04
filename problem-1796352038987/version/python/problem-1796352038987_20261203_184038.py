# Last updated: 12/3/2026, 6:40:38 PM
1class Solution:
2    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
3
4        size = len(arr)
5    
6        total = sum(arr[:k])
7
8        count = 1 if total / k >= threshold else 0
9
10        for i in range(k, size):
11            total = total + arr[i] - arr[i - k]
12            if total / k >= threshold:
13                count += 1
14
15        return count
16
17        
18
19        