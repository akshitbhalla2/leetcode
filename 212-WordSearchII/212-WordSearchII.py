# Last updated: 12/8/2026, 12:57:22 AM
class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False

    def addWord(self, word):
        cur = self
        for w in word:
            if w not in cur.children:
                cur.children[w] = TrieNode()
            cur = cur.children[w]
        cur.end = True

class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:

        # Approach 1: Trie-guided backtracking
        # Time: O(T + R * C * L * 3^L) worst case, including path-string construction
        # Space: O(T + L^2 + W * L) for the trie, search stack, and returned words
        root = TrieNode()
        for word in words:
            root.addWord(word)

        rows, cols = len(board), len(board[0])
        visited = set()
        result = []

        def dfs(r, c, node, word):
            if (r < 0) or (r == rows) or (c < 0) or (c == cols) or ((r, c) in visited) or (board[r][c] not in node.children):
                return

            visited.add((r, c))

            node = node.children[board[r][c]]
            word += board[r][c]

            if node.end:
                result.append(word)
                node.end = False

            dfs(r - 1, c, node, word)
            dfs(r + 1, c, node, word)
            dfs(r, c - 1, node, word)
            dfs(r, c + 1, node, word)

            visited.remove((r, c))

        for r in range(rows):
            for c in range(cols):
                dfs(r, c, root, "")

        return result
