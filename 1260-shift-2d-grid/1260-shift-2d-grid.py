class Solution:
    def shiftGrid(self, grid: list[list[int]], k: int) -> list[list[int]]:
        m = len(grid)
        n = len(grid[0])
        t = m * n
        k %= t
        r = [[0] * n for _ in range(m)]
        for i in range(m):
            row = grid[i]
            for j in range(n):
                p = (i * n + j + k) % t
                r[p // n][p % n] = row[j]
        return r