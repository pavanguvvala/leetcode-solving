class Solution:
    def countNegatives(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        row , col = m - 1, 0
        cn = 0
        while (row >= 0 and col < n) :
            if grid[row][col] < 0 :
                cn += n - col
                row -= 1
            else :
                col += 1
        return cn 