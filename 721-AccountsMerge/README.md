# 721. Accounts Merge

**Difficulty:** Medium<br>
**NeetCode course:** Advanced — Union-Find<br>
**Problem sets:** NeetCode 250<br>
[View on LeetCode](https://leetcode.com/problems/accounts-merge/)

---

Each account contains a name followed by email addresses. Accounts that share
an email belong to the same person, even if they are listed separately.
Merge the accounts and return each person's emails in sorted order. The
accounts may be returned in any order.

**Example:**

```
Input: accounts = [["John","johnsmith@mail.com","john_newyork@mail.com"],
                   ["John","johnsmith@mail.com","john00@mail.com"],
                   ["Mary","mary@mail.com"],
                   ["John","johnnybravo@mail.com"]]
Output: [["John","john00@mail.com","john_newyork@mail.com","johnsmith@mail.com"],
         ["Mary","mary@mail.com"],
         ["John","johnnybravo@mail.com"]]
```

**Constraints:**

- `1 <= accounts.length <= 1000`
- `2 <= accounts[i].length <= 10`
- `1 <= accounts[i][j].length <= 30`
- Names contain English letters, and each email is valid.
