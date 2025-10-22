class Solution:
    def convert(self, s: str, numRows: int) -> str:
        # Catch the trivial case
        if numRows == 1:
            return s

        zigInterval = (numRows - 1)
        cycleInterval = 2 * zigInterval
        printStrings = [""] * numRows

        for i in range(len(s)):
            prependSpace = ""
            #if i > zigInterval: # After the first vertical line
                #prependSpace = " " * ((i - 1) % zigInterval)
            if (i % cycleInterval) <= zigInterval:
                rowIndex = i % cycleInterval
            else:
                rowIndex = zigInterval - (i % zigInterval)
            
            printStrings[rowIndex] += prependSpace + s[i]

        output = ""
        for i in range(numRows):
            output += printStrings[i]
            #if i < zigInterval:
                #output += "\n"
        
        return output

solution = Solution()
print(solution.convert("01234567890123456789", 5))


