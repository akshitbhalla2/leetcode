# Last updated: 12/7/2026, 11:23:55 PM
class Trie:
    def __init__(self):
        self.children = {}
        self.end = False

class WordDictionary:

    # Approach 1: Trie with DFS for wildcard searches
    # Time: addWord O(L); search O(26^L) worst case for a word of length L
    # Space: O(T) for stored words; O(L) recursion stack per search
    def __init__(self):
        self.root = Trie()

    def addWord(self, word: str) -> None:
        cur = self.root
        for w in word:
            if w not in cur.children:
                cur.children[w] = Trie()
            cur = cur.children[w]
        cur.end = True

    def search(self, word: str) -> bool:

        def dfs(node, idx):
            if idx == len(word):
                return node.end

            cur = node
            if word[idx] != ".":
                if word[idx] not in cur.children:
                    return False
                return dfs(cur.children[word[idx]], idx + 1)

            for c in cur.children:
                if dfs(cur.children[c], idx + 1):
                    return True

            return False

        return dfs(self.root, 0)


# Your WordDictionary object will be instantiated and called as such:
# obj = WordDictionary()
# obj.addWord(word)
# param_2 = obj.search(word)
