class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        k = len(t)
        m = [-1] * n
        r = 0

        for i in range(n):
            while r < k and t[r] != s[i]:
                r += 1
            if r == k:
                break
            m[i] = r
            r += 1

        l = [-1] * n
        r = k - 1

        for i in range(n - 1, -1, -1):
            while r >= 0 and t[r] != s[i]:
                r -= 1
            if r < 0:
                break
            l[i] = r
            r -= 1

        for i in range(n):
            if i > 0 and m[i - 1] == -1:
                continue
            if i < n - 1 and l[i + 1] == -1:
                continue

            a = m[i - 1] if i > 0 else -1
            b = l[i + 1] if i < n - 1 else k

            if a + 1 < b:
                return True

        return False
