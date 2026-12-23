# 208. Implement Trie (Prefix Tree)

**Difficulty:** Medium<br>
**NeetCode course:** Advanced — Trie<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/implement-trie-prefix-tree/)

---

Implement a trie with `insert`, `search`, and `startsWith` operations.
`search` returns whether a word was inserted; `startsWith` returns whether
any inserted word has the given prefix.

**Example:**

```
Input: ["Trie", "insert", "search", "search", "startsWith", "insert", "search"]
       [[], ["apple"], ["apple"], ["app"], ["app"], ["app"], ["app"]]
Output: [null, null, true, false, true, null, true]
```

**Constraints:**

- `1 <= word.length, prefix.length <= 2000`
- Words and prefixes contain lowercase English letters.
- At most `3 * 10^4` operations will be performed.
