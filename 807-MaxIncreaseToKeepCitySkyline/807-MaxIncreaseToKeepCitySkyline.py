# Last updated: 4/20/2026, 1:17:49 AM
class Solution:
    def maxIncreaseKeepingSkyline(self, grid: List[List[int]]) -> int:

        # Approach 1: Compute row and column maxima
        # Time: O(rows * cols)
        # Space: O(rows * cols)
        import numpy as np

        t = np.array(grid)

        row_max = t.max(axis=1).reshape(-1, 1)
        col_max = t.max(axis=0).reshape(1, -1)
        
        result = np.minimum(row_max, col_max)

        return (result - t).sum()