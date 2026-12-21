from functools import lru_cache
class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n = len(s1)
        m = len(s2)
        @lru_cache(None)
        def f(i, j, d):
            if i == n and j == m:
                return d == 0

            if i < n and s1[i].isdigit():
                k = i
                while k < n and s1[k].isdigit():
                    k += 1
                    if f(k, j, d + int(s1[i:k])):
                        return True
                return False

            if j < m and s2[j].isdigit():
                k = j
                while k < m and s2[k].isdigit():
                    k += 1
                    if f(i, k, d - int(s2[j:k])):
                        return True
                return False

            if d == 0:
                if i < n and j < m and s1[i] == s2[j]:
                    return f(i + 1, j + 1, 0)
                return False
            if d > 0:
                if j < m:
                    return f(i, j + 1, d - 1)
                return False
            if i < n:
                return f(i + 1, j, d + 1)
            return False
        return f(0, 0, 0)