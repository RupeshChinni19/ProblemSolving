class Solution:
    def sequentialDigits(self, low: int, high: int) -> list[int]:
        result = []
        digits = "123456789"

        for i in range(len(digits)):
            for j in range(i + 2, len(digits) + 1):
                num = int(digits[i:j])

                if low <= num <= high:
                    result.append(num)

        return sorted(result)