class Solution:
    def reverse(self, x: int) -> int:
        isNegative = x < 0

        if isNegative:
            x = x * -1

        digits = []
        digitIndex = 1
        while x > 0:
            value = x % (10 ** digitIndex)
            digits.append(value // (10 ** (digitIndex - 1)))
            x -= value
            digitIndex += 1
            if digitIndex > 10:
                break

        try:
            output = 0
            for i in range(len(digits)):
                output *= 10
                output += digits[i]
            if (-2 ** 31) > output or output > (2 ** 31):
                raise ValueError("Beyond 32-bit bounds")
        except:
            return 0

        if isNegative:
            output *= -1

        return output

solution = Solution()
print(solution.reverse(123))
#assert(solution.reverse(123) == 321)
#assert(solution.reverse(-123) == -321)
#assert(solution.reverse(120) == 21)