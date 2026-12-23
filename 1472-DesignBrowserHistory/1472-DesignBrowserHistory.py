# Last updated: 12/22/2026, 10:52:31 PM
class ListNode:
    def __init__(self, val, prv=None, nxt=None):
        self.val = val
        self.prv = prv
        self.nxt = nxt


class BrowserHistory:

    # Approach 1: Doubly linked list
    # Time: visit O(1); back/forward O(steps)
    # Space: O(v) for visited pages

    def __init__(self, homepage: str):
        self.cur = ListNode(val=homepage, prv=None, nxt=None)

    def visit(self, url: str) -> None:
        node = ListNode(val=url, prv=self.cur, nxt=None)
        self.cur.nxt = node
        self.cur = node

    def back(self, steps: int) -> str:
        for _ in range(steps):
            if self.cur.prv:
                self.cur = self.cur.prv
        return self.cur.val

    def forward(self, steps: int) -> str:
        for _ in range(steps):
            if self.cur.nxt:
                self.cur = self.cur.nxt
        return self.cur.val

    # # Approach 2: Dynamic array with a current index
    # # Time: visit O(1) amortized; back/forward O(1)
    # # Space: O(v) for stored history entries, where v is the number of visits
    #
    # def __init__(self, homepage: str):
    #     self.history = [homepage]
    #     self.cur = 0
    #     self.end = 0
    #
    # def visit(self, url: str) -> None:
    #     self.cur += 1
    #     if self.cur < len(self.history):
    #         self.history[self.cur] = url
    #     else:
    #         self.history.append(url)
    #     self.end = self.cur
    #
    # def back(self, steps: int) -> str:
    #     self.cur = max(0, self.cur - steps)
    #     return self.history[self.cur]
    #
    # def forward(self, steps: int) -> str:
    #     self.cur = min(self.end, self.cur + steps)
    #     return self.history[self.cur]


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)
