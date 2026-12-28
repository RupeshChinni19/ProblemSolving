class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        d = [0] * (n + 1)
        for i in range(n):
            v = lights[i]
            if v > 0:
                d[max(0, i - v)] += 1
                d[min(n - 1, i + v) + 1] -= 1

        lit = [False] * n
        c = 0
        for i in range(n):
            c += d[i]
            lit[i] = c > 0

        r = 0
        i = 0
        while i < n:
            if lit[i]:
                i += 1
            else:
                r += 1
                i += 3
        return r