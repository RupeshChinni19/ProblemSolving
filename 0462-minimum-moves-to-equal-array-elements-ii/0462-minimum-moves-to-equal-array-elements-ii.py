class Solution:
    def minMoves2(self, nums: list[int]) -> int:
        nums.sort()
        m = nums[len(nums) // 2]
        r = 0
        for n in nums:
            r += abs(n - m)
        return r