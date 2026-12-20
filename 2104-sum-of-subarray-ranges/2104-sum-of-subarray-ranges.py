class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        def f(a):
            l = [0] * n
            r = [0] * n
            st = []
            for i in range(n):
                while st and a[st[-1]] > a[i]:
                    st.pop()
                l[i] = i - (st[-1] if st else -1)
                st.append(i)
            st = []
            for i in range(n - 1, -1, -1):
                while st and a[st[-1]] >= a[i]:
                    st.pop()
                r[i] = (st[-1] if st else n) - i
                st.append(i)
            s = 0
            for i in range(n):
                s += a[i] * l[i] * r[i]
            return s

        return -f([-x for x in nums]) - f(nums)