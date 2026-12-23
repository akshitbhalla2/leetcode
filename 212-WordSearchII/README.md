# 212. Word Search II

**Difficulty:** Hard<br>
**NeetCode course:** Advanced — Trie<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/word-search-ii/)

---

Given an `m x n` board of letters and a list of words, return all words that
can be formed by traversing adjacent cells horizontally or vertically.
Each cell may be used only once per word.

**Example 1:**

![A letter grid containing the words oath and eat](https://assets.leetcode.com/uploads/2020/11/07/search1.jpg)

```
Input: board = [["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]]
       words = ["oath","pea","eat","rain"]
Output: ["eat","oath"]
```

**Example 2:**

![A 2-by-2 letter grid](https://assets.leetcode.com/uploads/2020/11/07/search2.jpg)

```
Input: board = [["a","b"],["c","d"]], words = ["abcb"]
Output: []
```

**Constraints:**

- `m == board.length`
- `n == board[i].length`
- `1 <= m, n <= 12`
- `board[i][j]` is a lowercase English letter.
- `1 <= words.length <= 3 * 10^4`
- `1 <= words[i].length <= 10`
