# Last updated: 12/5/2026, 1:34:20 AM
1class NumMatrix:
2
3    def __init__(self, matrix: list[list[int]]):
4    
5        rows, cols = len(matrix), len(matrix[0])
6        self.prefix = [[0 for _ in range(cols + 1)] for _ in range(rows + 1)]
7
8        for i in range(1, rows + 1):
9            for j in range(1, cols + 1):
10                self.prefix[i][j] = (
11                    matrix[i-1][j-1]
12                    + self.prefix[i-1][j]
13                    + self.prefix[i][j-1]
14                    - self.prefix[i-1][j-1]
15                )
16
17    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
18        return (
19            self.prefix[row2 + 1][col2 + 1]
20            - self.prefix[row1][col2 + 1]
21            - self.prefix[row2 + 1][col1]
22            + self.prefix[row1][col1]
23        )
24
25# Your NumMatrix object will be instantiated and called as such:
26# obj = NumMatrix(matrix)
27# param_1 = obj.sumRegion(row1,col1,row2,col2)