# Last updated: 12/22/2026, 6:25:48 PM
1# from bisect import bisect_left
2
3def bisect_left(nums, target, lo=0):
4    left, right = lo, len(nums)
5
6    while left < right:
7        mid = (left + right) // 2
8
9        if nums[mid] < target:
10            left = mid + 1
11        else:
12            right = mid
13
14    return left
15
16
17class MyCalendar:
18
19    def __init__(self):
20        self.bookings = []
21        
22    def book(self, startTime: int, endTime: int) -> bool:
23        i = bisect_left(self.bookings, (startTime, endTime))
24
25        if i > 0 and self.bookings[i - 1][1] > startTime:
26            return False
27
28        if i < len(self.bookings) and self.bookings[i][0] < endTime:
29            return False
30
31        self.bookings.insert(i, (startTime, endTime))
32        return True
33
34
35# Your MyCalendar object will be instantiated and called as such:
36# obj = MyCalendar()
37# param_1 = obj.book(startTime,endTime)