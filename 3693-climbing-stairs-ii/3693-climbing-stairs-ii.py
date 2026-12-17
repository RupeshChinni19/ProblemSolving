class Solution:
    def climbStairs(self, n: int, costs: List[int]) -> int:
        d = [0] * (n + 1)
        for j in range(1, n + 1):
            m = float('inf')
            for k in range(1, 4):
                if j - k >= 0:
                    m = min(m, d[j - k] + k * k)
            d[j] = m + costs[j - 1]
        return d[n]