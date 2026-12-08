# Last updated: 12/7/2026, 10:41:06 PM
1class TrieNode:
2    def __init__(self):
3        self.children = {}
4        self.end = False
5
6class Trie:
7
8    def __init__(self):
9        self.root = TrieNode()
10
11    def insert(self, word: str) -> None:
12        cur = self.root
13        for w in word:
14            if w not in cur.children:
15                cur.children[w] = TrieNode()
16            cur = cur.children[w]
17        cur.end = True
18
19    def search(self, word: str) -> bool:
20        cur = self.root
21        for w in word:
22            if w not in cur.children:
23                return False
24            cur = cur.children[w]
25        return cur.end
26        
27    def startsWith(self, prefix: str) -> bool:
28        cur = self.root
29        for p in prefix:
30            if p not in cur.children:
31                return False
32            cur = cur.children[p]
33        return True
34
35
36# Your Trie object will be instantiated and called as such:
37# obj = Trie()
38# obj.insert(word)
39# param_2 = obj.search(word)
40# param_3 = obj.startsWith(prefix)