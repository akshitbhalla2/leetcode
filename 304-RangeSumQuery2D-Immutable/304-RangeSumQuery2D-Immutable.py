# Last updated: 12/5/2026, 1:34:20 AM
class NumMatrix:

    # Approach 1: 2D prefix sums
    # Time: __init__ O(rows * cols); sumRegion O(1)
    # Space: O(rows * cols)
    def __init__(self, matrix: list[list[int]]):

        rows, cols = len(matrix), len(matrix[0])
        self.prefix = [[0 for _ in range(cols + 1)] for _ in range(rows + 1)]

        for i in range(1, rows + 1):
            for j in range(1, cols + 1):
                self.prefix[i][j] = (
                    matrix[i-1][j-1]
                    + self.prefix[i-1][j]
                    + self.prefix[i][j-1]
                    - self.prefix[i-1][j-1]
                )

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        return (
            self.prefix[row2 + 1][col2 + 1]
            - self.prefix[row1][col2 + 1]
            - self.prefix[row2 + 1][col1]
            + self.prefix[row1][col1]
        )

    # Approach 2: 2D segment tree
    # Time: build O(rows * cols); query and point update O(log(rows + 1) * log(cols + 1))
    # Space: O(rows * cols)

    # Approach 3: 2D Fenwick tree
    # Time: build O(rows * cols) with linear construction;
    # query and point update O(log(rows + 1) * log(cols + 1))
    # Space: O(rows * cols)

# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)
