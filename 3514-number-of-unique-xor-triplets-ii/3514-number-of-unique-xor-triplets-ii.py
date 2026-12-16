class Solution:
    def uniqueXorTriplets(self, nums: List[int]) -> int:
        u = list(set(nums))
        m = 2048
        p = [False] * m
        for a in u:
            for b in u:
                p[a ^ b] = True
        d = [x for x in range(m) if p[x]]

        r = [False] * m
        for x in d:
            for c in u:
                r[x ^ c] = True
        return sum(r)