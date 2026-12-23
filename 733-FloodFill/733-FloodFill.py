# Last updated: 11/29/2026, 9:06:48 PM

class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:

        rows, cols = len(image), len(image[0])
        original = image[sr][sc]

        if original == color:
            return image

        # Approach 1: Depth-first search
        # Time: O(rows * cols)
        # Space: O(rows * cols) worst case for the recursion stack
        # A large region can make recursion depth O(rows * cols) and exceed Python's recursion limit.
        def dfs(r, c):
            if (r < 0) or (r == rows) or (c < 0) or (c == cols) or (image[r][c] != original):
                return

            image[r][c] = color

            dfs(r - 1, c)
            dfs(r + 1, c)
            dfs(r, c - 1)
            dfs(r, c + 1)

        dfs(sr, sc)

        return image
