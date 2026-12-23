# 212. Word Search II

**Difficulty:** Hard<br>
**NeetCode course:** Advanced — Trie<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/word-search-ii/)

---

Given an `m x n` board of letters and a list of words, return all words that
can be formed by traversing adjacent cells horizontally or vertically.
Each cell may be used only once per word.

**Example:**

```
Input: board = [["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]]
       words = ["oath","pea","eat","rain"]
Output: ["eat","oath"]
```

**Constraints:**

- `m == board.length`
- `n == board[i].length`
- `1 <= m, n <= 12`
- `board[i][j]` is a lowercase English letter.
- `1 <= words.length <= 3 * 10^4`
- `1 <= words[i].length <= 10`
