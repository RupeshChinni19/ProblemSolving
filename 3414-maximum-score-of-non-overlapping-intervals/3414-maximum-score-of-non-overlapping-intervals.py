from bisect import bisect_right
class Solution:
    def maximumWeight(self, intervals: List[List[int]]) -> List[int]:
        n = len(intervals)
        arr = sorted((s, e, w, i) for i, (s, e, w) in enumerate(intervals))
        starts = [x[0] for x in arr]
        nxt = []
        for s, e, w, idx in arr:
            nxt.append(bisect_right(starts, e))

        dp = [[(0, ()) for _ in range(n + 1)]]

        for k in range(1, 5):
            curr = [(0, ()) for _ in range(n + 1)]
            for i in range(n - 1, -1, -1):
                skip = curr[i + 1]

                s, e, w, idx = arr[i]
                next_score, next_indices = dp[k - 1][nxt[i]]

                take = (
                    w + next_score,
                    tuple(sorted((idx,) + next_indices))
                )

                if take[0] > skip[0]:
                    curr[i] = take
                elif take[0] < skip[0]:
                    curr[i] = skip
                else:
                    curr[i] = min(take, skip, key=lambda x: x[1])
            dp.append(curr)
        return list(dp[4][0][1])