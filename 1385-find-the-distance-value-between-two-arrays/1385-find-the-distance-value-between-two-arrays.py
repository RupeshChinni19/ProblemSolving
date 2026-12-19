class Solution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
        arr2.sort()
        r = 0
        for n in arr1:
            i = bisect_left(arr2, n)
            ok = True
            if i < len(arr2) and arr2[i] - n <= d:
                ok = False
            if i > 0 and n - arr2[i - 1] <= d:
                ok = False
            if ok:
                r += 1
        return r