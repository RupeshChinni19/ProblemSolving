class Solution:
    def largestInteger(self, nums: List[int], k: int) -> int:
        n = len(nums)
        c = {}
        for i in range(n - k + 1):
            for v in set(nums[i:i + k]):
                c[v] = c.get(v, 0) + 1
        r = -1
        for v, t in c.items():
            if t == 1 and v > r:
                r = v
        return r