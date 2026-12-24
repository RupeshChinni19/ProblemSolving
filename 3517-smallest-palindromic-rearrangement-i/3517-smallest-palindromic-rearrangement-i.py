class Solution:
    def smallestPalindrome(self, s: str) -> str:
        f = [0] * 26
        for ch in s:
            f[ord(ch) - 97] += 1
        h = []
        m = ""
        for i in range(26):
            c = chr(97 + i)
            h.append(c * (f[i] // 2))
            if f[i] % 2:
                m = c

        left = "".join(h)
        return left + m + left[::-1]
        