class Solution:
    def stoneGameIX(self, stones: list[int]) -> bool:
        r = [0, 0, 0]
        for n in stones:
            r[n % 3] += 1
        if r[0] % 2 == 0:
            return r[1] >= 1 and r[2] >= 1

        return abs(r[1] - r[2]) > 2