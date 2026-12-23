# Last updated: 12/22/2026, 8:01:30 PM
1from collections import OrderedDict  # get/set: O(1), move_to_end: O(1), popitem: O(1), space: O(n)
2
3class LRUCache:
4
5    def __init__(self, capacity: int):
6        self.capacity = capacity
7        self.cache = OrderedDict()
8        
9    def get(self, key: int) -> int:
10        if key not in self.cache:
11            return -1
12        self.cache.move_to_end(key)
13        return self.cache[key]
14
15    def put(self, key: int, value: int) -> None:
16        self.cache[key] = value
17        self.cache.move_to_end(key)
18
19        if len(self.cache) > self.capacity:
20            self.cache.popitem(last=False)
21
22
23# Your LRUCache object will be instantiated and called as such:
24# obj = LRUCache(capacity)
25# param_1 = obj.get(key)
26# obj.put(key,value)