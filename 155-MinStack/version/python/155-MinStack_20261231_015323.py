# Last updated: 12/31/2026, 1:53:23 AM
1class MinStack:
2
3    def __init__(self):
4        self.stack = []
5
6    def push(self, value: int) -> None:
7        minimum = value if not self.stack else min(value, self.getMin())
8        self.stack.append((value, minimum))
9
10    def pop(self) -> None:
11        self.stack.pop()
12
13    def top(self) -> int:
14        return self.stack[-1][0]
15
16    def getMin(self) -> int:
17        return self.stack[-1][1] 
18        
19
20
21# Your MinStack object will be instantiated and called as such:
22# obj = MinStack()
23# obj.push(value)
24# obj.pop()
25# param_3 = obj.top()
26# param_4 = obj.getMin()