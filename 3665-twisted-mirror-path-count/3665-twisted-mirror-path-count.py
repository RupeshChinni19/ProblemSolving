class Solution:
    def uniquePaths(self, grid: List[List[int]]) -> int:
        MOD = 10**9 + 7
        m = len(grid)
        n = len(grid[0])
        A = [[0] * (n + 1) for _ in range(m + 1)]
        B = [[0] * (n + 1) for _ in range(m + 1)]
        A[0][0] = 1
        for i in range(m):
            for j in range(n):
                a = A[i][j]
                b = B[i][j]
                if grid[i][j] == 1:
                    if i + 1 < m:
                        B[i + 1][j] = (B[i + 1][j] + a) % MOD
                    if j + 1 < n:
                        A[i][j + 1] = (A[i][j + 1] + b) % MOD
                else:
                    t = (a + b) % MOD
                    if j + 1 < n:
                        A[i][j + 1] = (A[i][j + 1] + t) % MOD
                    if i + 1 < m:
                        B[i + 1][j] = (B[i + 1][j] + t) % MOD
        return (A[m - 1][n - 1] + B[m - 1][n - 1]) % MOD