class Solution:
    def gcdOfOddEvenSums(self, n: int) -> int:
        odd_sum = 0
        even_sum = 0
        for i in range(1, n + 1):
            odd_sum += 2 * i - 1
            even_sum += 2 * i

        while even_sum:
            odd_sum, even_sum = even_sum, odd_sum % even_sum
        return odd_sum
