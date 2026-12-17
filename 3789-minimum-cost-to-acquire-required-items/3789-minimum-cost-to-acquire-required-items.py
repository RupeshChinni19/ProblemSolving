class Solution:
    def minimumCost(self, cost1: int, cost2: int, costBoth: int, need1: int, need2: int) -> int:
        a = min(need1, need2)
        b = max(need1, need2)
        c1 = cost1 if need1 > need2 else cost2

        r = need1 * cost1 + need2 * cost2

        r = min(r, a * costBoth + (b - a) * min(c1, costBoth))

        r = min(r, a * min(cost1 + cost2, costBoth) + (b - a) * min(c1, costBoth))

        r = min(r, b * costBoth)
        return r