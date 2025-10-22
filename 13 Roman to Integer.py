class Solution:
    def romanToInt(self, s: str) -> int:
        returnInt = 0

        i = len(s) - 1
        while i >= 0:
            # Do stuff
            if s[i] == "I":
                returnInt += 1
            elif s[i] == "V":
                if i > 0 and s[i - 1] == "I":
                    returnInt += 4
                    i -= 1
                else:
                    returnInt += 5
            elif s[i] == "X":
                if i > 0 and s[i - 1] == "I":
                    returnInt += 9
                    i -= 1
                else:
                    returnInt += 10
            elif s[i] == "L":
                if i > 0 and s[i - 1] == "X":
                    returnInt += 40
                    i -= 1
                else:
                    returnInt += 50
            elif s[i] == "C":
                if i > 0 and s[i - 1] == "X":
                    returnInt += 90
                    i -= 1
                else:
                    returnInt += 100
            elif s[i] == "D":
                if i > 0 and s[i - 1] == "C":
                    returnInt += 400
                    i -= 1
                else:
                    returnInt += 500
            elif s[i] == "M":
                if i > 0 and s[i - 1] == "C":
                    returnInt += 900
                    i -= 1
                else:
                    returnInt += 1000

            # Work backwards through the string
            i -= 1

        return returnInt

solution = Solution()

print(f"romanToInt(\"III\") = {solution.romanToInt('III')}")
print(f"romanToInt(\"LVIII\") = {solution.romanToInt('LVIII')}")
print(f"romanToInt(\"MCMXCIV\") = {solution.romanToInt('MCMXCIV')}")
