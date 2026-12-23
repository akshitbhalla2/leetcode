# Last updated: 12/22/2026, 8:01:30 PM
from collections import OrderedDict  # get/set: O(1), move_to_end: O(1), popitem: O(1), space: O(n)

# Approach 1: OrderedDict
# Time: O(1) average per get/put
# Space: O(capacity)

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key: int, value: int) -> None:
        self.cache[key] = value
        self.cache.move_to_end(key)

        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)


# Approach 2 (not implemented): Hash map + doubly linked list
# Time: O(1) average per get/put
# Space: O(capacity)

# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)
