class Solution:
    def evaluate(self, s: str, knowledge: list[list[str]]) -> str:
        d = {}
        for k, v in knowledge:
            d[k] = v
        r = []
        i = 0
        n = len(s)
        while i < n:
            if s[i] == '(':
                j = s.index(')', i)
                key = s[i + 1:j]
                r.append(d.get(key, '?'))
                i = j + 1
            else:
                r.append(s[i])
                i += 1
        return "".join(r)
        