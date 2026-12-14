class Solution:
    def minMoves(self, nums: list[int]) -> int:
        m = min(nums)
        r = 0
        for n in nums:
            r += n - m
        return r