class Solution:
    def resultArray(self, nums: List[int], k: int) -> List[int]:
        r = [0] * k
        c = [0] * k
        for n in nums:
            m = n % k
            t = [0] * k
            t[m] += 1
            for x in range(k):
                if c[x]:
                    t[(x * m) % k] += c[x]
            c = t
            for x in range(k):
                r[x] += c[x]
        return r
