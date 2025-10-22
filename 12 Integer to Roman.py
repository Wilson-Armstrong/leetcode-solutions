class Solution:
    def intToRoman(self, num: int) -> str:
        returnString = ""
        if num >= 1000:
            numThousand = num // 1000
            returnString += ("M" * numThousand)
            num -= numThousand * 1000
        if num >= 100:
            if num >= 900:
                returnString += ("CM")
                num -= 900
            elif 400 <= num and num < 500:
                returnString += ("CD")
                num -= 400
            elif num >= 500:
                returnString += ("D")
                num -= 500
            if num >= 100:
                numHundred = num // 100
                returnString += ("C" * numHundred)
                num -= 100 * numHundred
        if num >= 10:
            if num >= 90:
                returnString += ("XC")
                num -= 90
            elif 40 <= num and num < 50:
                returnString += ("XL")
                num -= 40
            elif num >= 50:
                returnString += ("L")
                num -= 50
            if num >= 10:
                numTen = num // 10
                returnString += ("X" * numTen)
                num -= 10 * numTen
        if num == 9:
            returnString += ("IX")
            num -= 9
        elif num == 4:
            returnString += ("IV")
            num -= 4
        elif num >= 5:
            returnString += ("V")
            num -= 5
        if num != 0:
            numOne = num
            returnString += ("I" * numOne)
            num -= numOne
            
        return returnString
    
solution = Solution()

for num in range(10, 200, 10):
    print(f"intToRoman({num}) = {solution.intToRoman(num)}")