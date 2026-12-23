# Last updated: 12/22/2026, 6:25:48 PM
# from bisect import bisect_left

def bisect_left(nums, target, lo=0):
    left, right = lo, len(nums)

    while left < right:
        mid = (left + right) // 2

        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid

    return left


class MyCalendar:

    # Approach 1: Sorted list with binary-search insertion point
    # Time: O(n) per booking, due to list insertion
    # Space: O(n) for stored bookings
    def __init__(self):
        self.bookings = []

    def book(self, startTime: int, endTime: int) -> bool:

        # Find the insertion point in O(log n); list insertion dominates at O(n).
        i = bisect_left(self.bookings, (startTime, endTime))

        if i > 0 and self.bookings[i - 1][1] > startTime:
            return False

        if i < len(self.bookings) and self.bookings[i][0] < endTime:
            return False

        self.bookings.insert(i, (startTime, endTime))
        return True

        # Better time complexity: AVL Tree, Segment Tree, and Interval Tree


# Your MyCalendar object will be instantiated and called as such:
# obj = MyCalendar()
# param_1 = obj.book(startTime,endTime)
