# Last updated: 12/7/2026, 11:23:55 PM
1class Trie:
2    def __init__(self):
3        self.children = {}
4        self.end = False
5
6class WordDictionary:
7
8    def __init__(self):
9        self.root = Trie()
10
11    def addWord(self, word: str) -> None:
12        cur = self.root
13        for w in word:
14            if w not in cur.children:
15                cur.children[w] = Trie()
16            cur = cur.children[w]
17        cur.end = True
18
19    def search(self, word: str) -> bool:
20   
21        def dfs(node, idx):
22            if idx == len(word):
23                return node.end
24
25            cur = node
26            if word[idx] != ".":
27                if word[idx] not in cur.children:
28                    return False
29                return dfs(cur.children[word[idx]], idx + 1)
30
31            for c in cur.children:
32                if dfs(cur.children[c], idx + 1):
33                    return True
34
35            return False
36        
37        return dfs(self.root, 0)
38
39# Your WordDictionary object will be instantiated and called as such:
40# obj = WordDictionary()
41# obj.addWord(word)
42# param_2 = obj.search(word)