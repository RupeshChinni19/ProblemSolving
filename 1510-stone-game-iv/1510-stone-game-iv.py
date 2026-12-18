class Solution:
    def winnerSquareGame(self, n: int) -> bool:
        d = [False] * (n + 1)
        for i in range(1, n + 1):
            k = 1
            while k * k <= i:
                if not d[i - k * k]:
                    d[i] = True
                    break
                k += 1
        return d[n]