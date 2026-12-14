class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def count_orientation(matrix: list[list[int]]) -> int:
            rows, cols = len(matrix), len(matrix[0])
            dp = [[0] * cols for _ in range(rows)]
            total = 0
            for r in range(rows - 1, -1, -1):
                for c in range(cols):
                    if matrix[r][c]:
                        height = 1
                        if 0 < c < cols - 1 and r + 1 < rows and matrix[r + 1][c]:
                            height += min(dp[r + 1][c - 1], dp[r + 1][c + 1])
                        dp[r][c] = height
                        total += height - 1
            return total

        return count_orientation(grid) + count_orientation(grid[::-1])
