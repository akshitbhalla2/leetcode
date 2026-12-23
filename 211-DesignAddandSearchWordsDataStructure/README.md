# 211. Design Add and Search Words Data Structure

**Difficulty:** Medium<br>
**NeetCode course:** Advanced — Trie<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/design-add-and-search-words-data-structure/)

---

Design a data structure that supports adding words and searching for words.
The search pattern may contain `.` characters, each matching any single
letter.

**Example:**

```
Input: ["WordDictionary", "addWord", "addWord", "addWord", "search", "search", "search", "search"]
       [[], ["bad"], ["dad"], ["mad"], ["pad"], ["bad"], [".ad"], ["b.."]]
Output: [null, null, null, null, false, true, true, true]
```

**Constraints:**

- `1 <= word.length <= 25`
- Words contain lowercase English letters.
- Search patterns contain lowercase English letters or `.`.
- At most `10^4` calls will be made to `addWord` and `search`.
