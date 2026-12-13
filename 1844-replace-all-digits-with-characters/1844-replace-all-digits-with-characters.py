class Solution:
    def replaceDigits(self, s: str) -> str:
        r = list(s)
        for n in range(1, len(r), 2):
            m = ord(r[n - 1]) + int(r[n])
            r[n] = chr(m)
        return "".join(r)