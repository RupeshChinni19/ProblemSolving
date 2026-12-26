class Solution:
    def minimumPushes(self, word: str) -> int:
        f = [0] * 26
        for ch in word:
            f[ord(ch) - 97] += 1
        f.sort(reverse=True)
        r = 0
        for i in range(26):
            r += f[i] * (i // 8 + 1)
        return r