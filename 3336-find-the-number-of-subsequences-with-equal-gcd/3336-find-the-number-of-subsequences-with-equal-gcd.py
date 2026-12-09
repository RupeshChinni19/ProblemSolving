from math import gcd
from typing import List

class Solution:
    def subsequencePairCount(self, nums: List[int]) -> int:
        mod = 10**9 + 7
        dp = [[0] * 201 for _ in range(201)]
        dp[0][0] = 1

        for num in nums:
            new_dp = [row[:] for row in dp]

            for a in range(201):
                for b in range(201):
                    if dp[a][b] == 0:
                        continue

                    new_a = gcd(a, num)
                    new_b = gcd(b, num)

                    new_dp[new_a][b] = (new_dp[new_a][b] + dp[a][b]) % mod
                    new_dp[a][new_b] = (new_dp[a][new_b] + dp[a][b]) % mod

            dp = new_dp

        return sum(dp[i][i] for i in range(1, 201)) % mod