# Last updated: 12/8/2026, 12:57:22 AM
1class TrieNode:
2    def __init__(self):
3        self.children = {}
4        self.end = False
5
6    def addWord(self, word):
7        cur = self
8        for w in word:
9            if w not in cur.children:
10                cur.children[w] = TrieNode()
11            cur = cur.children[w]
12        cur.end = True
13
14class Solution:
15    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
16
17        root = TrieNode()
18        for word in words:
19            root.addWord(word)
20        
21        rows, cols = len(board), len(board[0])
22        visited = set()
23        result = []
24
25        def dfs(r, c, node, word):
26            if (r < 0) or (r == rows) or (c < 0) or (c == cols) or ((r, c) in visited) or (board[r][c] not in node.children):
27                return
28            
29            visited.add((r, c))
30
31            node = node.children[board[r][c]]
32            word += board[r][c]
33
34            if node.end:
35                result.append(word)
36                node.end = False
37
38            dfs(r - 1, c, node, word)
39            dfs(r + 1, c, node, word)
40            dfs(r, c - 1, node, word)
41            dfs(r, c + 1, node, word)
42
43            visited.remove((r, c))
44
45        for r in range(rows):
46            for c in range(cols):
47                dfs(r, c, root, "")
48        
49        return result
50