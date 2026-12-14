class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def f(g):
            m = len(g)
            n = len(g[0])
            p = g[m - 1][:]
            r = 0
            for i in range(m - 2, -1, -1):
                row = g[i]
                c = [0] * n
                for j in range(1, n - 1):
                    if row[j]:
                        v = min(p[j - 1], p[j], p[j + 1]) + 1
                        c[j] = v
                        r += v - 1
                if row[0]:
                    c[0] = 1
                if row[n - 1]:
                    c[n - 1] = 1
                p = c
            return r

        return f(grid) + f(grid[::-1])