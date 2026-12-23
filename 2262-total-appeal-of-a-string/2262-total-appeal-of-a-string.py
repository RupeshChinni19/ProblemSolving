class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        r = 0
        for i, ch in enumerate(s):
            c = ord(ch) - 97
            r += (i - last[c]) * (len(s) - i)
            last[c] = i
        return r