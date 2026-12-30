class Solution:
    def lexGreaterPermutation(self, s: str, target: str) -> str:
        n = len(s)
        c = [0] * 26
        for ch in s:
            c[ord(ch) - 97] += 1
        m = 0
        while m < n and c[ord(target[m]) - 97] > 0:
            c[ord(target[m]) - 97] -= 1
            m += 1

        p = m
        if p == n:
            p = n - 1
            c[ord(target[p]) - 97] += 1
        while p >= 0:
            t = ord(target[p]) - 97
            for x in range(t + 1, 26):
                if c[x] > 0:
                    c[x] -= 1
                    rest = "".join(chr(97 + i) * c[i] for i in range(26))
                    return target[:p] + chr(97 + x) + rest
            p -= 1
            if p >= 0:
                c[ord(target[p]) - 97] += 1
        return ""
