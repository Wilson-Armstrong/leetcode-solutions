class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longestString = ""
        currentString = ""

        for i in range(len(s)):
            if s[i] in currentString: # Char repeats
                oldCharIndex = currentString.index(s[i])
                currentString = currentString[oldCharIndex + 1:]
            currentString += s[i]
            if len(currentString) > len(longestString):
                longestString = currentString
        
        return len(longestString)

solution = Solution()
assert(solution.lengthOfLongestSubstring("abcabcbb") == 3)
assert(solution.lengthOfLongestSubstring("bbbbb") == 1)
assert(solution.lengthOfLongestSubstring("pwwkew") == 3)
