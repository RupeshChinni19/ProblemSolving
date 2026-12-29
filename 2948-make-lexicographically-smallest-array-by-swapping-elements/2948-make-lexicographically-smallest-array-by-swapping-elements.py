class Solution:
    def lexicographicallySmallestArray(self, nums: List[int], limit: int) -> List[int]:
        n = len(nums)
        idx = sorted(range(n), key=lambda i: nums[i])
        r = [0] * n
        i = 0
        while i < n:
            j = i
            while j + 1 < n and nums[idx[j + 1]] - nums[idx[j]] <= limit:
                j += 1
            pos = sorted(idx[i:j + 1])
            for k in range(len(pos)):
                r[pos[k]] = nums[idx[i + k]]
            i = j + 1
        return r
        