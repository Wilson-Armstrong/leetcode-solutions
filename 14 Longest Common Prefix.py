"""
Write a function to find the longest common prefix string amongst an array of strings.

If there is no common prefix, return an empty string "".
"""

class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if len(strs) == 1:
            return strs[0]
        
        returnString = ""
        
        testString = min(strs, key=len)
        strs.remove(testString)

        for i in range(len(testString)):
            for compareString in strs:
                if testString[i] != compareString[i]:
                    return returnString
            returnString += testString[i]

        return returnString

solution = Solution()
print(f'longestCommonPrefix(["flower", "flow", "flight"]) = {solution.longestCommonPrefix(["flower", "flow", "flight"])}, expect: "fl"')
print(f'longestCommonPrefix(["dog", "racecar", "car"]) = {solution.longestCommonPrefix(["dog", "racecar", "car"])}, expect: ""')
