from math import gcd

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = a * b // gcd(a, b)
        ac = a * c // gcd(a, c)
        bc = b * c // gcd(b, c)
        abc = ab * c // gcd(ab, c)

        lo = 1
        hi = 2 * 10**9
        while lo < hi:
            m = (lo + hi) // 2
            k = m // a + m // b + m // c - m // ab - m // ac - m // bc + m // abc
            if k >= n:
                hi = m
            else:
                lo = m + 1
        return lo