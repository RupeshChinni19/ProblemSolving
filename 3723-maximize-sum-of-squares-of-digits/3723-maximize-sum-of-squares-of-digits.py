class Solution:
    def maxSumOfSquares(self, num: int, sum: int) -> str:
        if sum > 9 * num:
            return ""
        r = sum // 9
        m = sum % 9
        n = num - r - (1 if m else 0)
        return "9" * r + (str(m) if m else "") + "0" * n