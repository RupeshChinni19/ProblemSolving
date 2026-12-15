class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m = len(land)
        n = len(land[0])
        r = []
        for i in range(m):
            for j in range(n):
                if land[i][j] == 1 and (i == 0 or land[i - 1][j] == 0) and (j == 0 or land[i][j - 1] == 0):
                    a = i
                    b = j
                    while a + 1 < m and land[a + 1][j] == 1:
                        a += 1
                    while b + 1 < n and land[i][b + 1] == 1:
                        b += 1
                    r.append([i, j, a, b])
        return r