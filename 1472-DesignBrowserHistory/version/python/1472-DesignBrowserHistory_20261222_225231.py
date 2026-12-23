# Last updated: 12/22/2026, 10:52:31 PM
1class ListNode:
2    def __init__(self, val, prv=None, nxt=None):
3        self.val = val
4        self.prv = prv
5        self.nxt = nxt
6
7class BrowserHistory:
8
9    def __init__(self, homepage: str):
10        self.cur = ListNode(val=homepage, prv=None, nxt=None)
11
12    def visit(self, url: str) -> None:
13        node = ListNode(val=url, prv=self.cur, nxt=None)
14        self.cur.nxt = node
15        self.cur = node
16
17    def back(self, steps: int) -> str:
18        for _ in range(steps):
19            if self.cur.prv:            
20                self.cur = self.cur.prv  
21        return self.cur.val
22
23    def forward(self, steps: int) -> str:
24        for _ in range(steps):
25            if self.cur.nxt:
26                self.cur = self.cur.nxt
27        return self.cur.val
28
29
30# Your BrowserHistory object will be instantiated and called as such:
31# obj = BrowserHistory(homepage)
32# obj.visit(url)
33# param_2 = obj.back(steps)
34# param_3 = obj.forward(steps)