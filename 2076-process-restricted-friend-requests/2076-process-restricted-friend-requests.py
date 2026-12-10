class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        result = []
        for u, v in requests:
            a = find(u)
            b = find(v)
            if a == b:
                result.append(True)
                continue
            allowed = True
            for x, y in restrictions:
                p = find(x)
                q = find(y)
                if (p == a and q == b) or (p == b and q == a):
                    allowed = False
                    break
            if allowed:
                parent[a] = b
            result.append(allowed)
        return result