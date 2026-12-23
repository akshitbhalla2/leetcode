# My Calendar I

Implement a calendar that accepts an event only when its half-open interval `[startTime, endTime)` does not overlap any existing booking.

The solution stores bookings in sorted order and uses binary search to locate and check the insertion point.
