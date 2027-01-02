class Solution:
    def secondHighest(self, s: str) -> int:
        a = -1
        b = -1
        for ch in s:
            if ch.isdigit():
                d = int(ch)
                if d > a:
                    b = a
                    a = d
                elif d < a and d > b:
                    b = d
        return b