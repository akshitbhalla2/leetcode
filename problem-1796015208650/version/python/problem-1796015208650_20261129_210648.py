# Last updated: 11/29/2026, 9:06:48 PM
1class Solution:
2    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
3
4        rows, cols = len(image), len(image[0])
5        original = image[sr][sc]
6
7        if original == color:
8            return image
9
10        def dfs(r, c):
11            if (r < 0) or (r == rows) or (c < 0) or (c == cols) or (image[r][c] != original):
12                return
13
14            image[r][c] = color
15
16            dfs(r - 1, c)
17            dfs(r + 1, c)
18            dfs(r, c - 1)
19            dfs(r, c + 1)
20
21        dfs(sr, sc)
22
23        return image
24        