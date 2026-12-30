class Solution:
    def maxDepthAfterSplit(self, seq: str) -> list[int]:
        r = []
        d = 0
        for ch in seq:
            if ch == '(':
                d += 1
                r.append(d % 2)
            else:
                r.append(d % 2)
                d -= 1
        return r