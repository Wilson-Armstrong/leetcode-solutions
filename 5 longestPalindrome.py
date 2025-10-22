class Solution:
    def maxPalindromeFromIndex(self, s: str, i: int) -> str:
        # What is the biggest palindrome that has s[i] in its middle?
        longest = s[i]

        # Check for odd length palindromes
        current = s[i]
        checkLo = i
        checkHi = i

        while checkLo > 0 and checkHi < (len(s) - 1):
            checkLo -= 1
            checkHi += 1
            if s[checkLo] == s[checkHi]:
                current = s[checkLo] + current + s[checkHi]
                if len(current) > len(longest):
                    longest = current
            else:
                break
        
        # Check for even palindromes (using i as the left-of-center index)
        if i < (len(s) - 1) and s[i] == s[i + 1]:
            current = s[i : i+2]
            if len(current) > len(longest):
                longest = current

            checkLo = i
            checkHi = i + 1

            while checkLo > 0 and checkHi < (len(s) - 1):
                checkLo -= 1
                checkHi += 1
                if s[checkLo] == s[checkHi]:
                    current = s[checkLo] + current + s[checkHi]
                    if len(current) > len(longest):
                        longest = current
                else:
                    break
        
        return longest

    def longestPalindrome(self, s: str) -> str:
        longest = s[0]

        for i in range(len(s)):
            localLongest = self.maxPalindromeFromIndex(s, i)
            if len(localLongest) > len(longest):
                longest = localLongest
        
        return longest


solution =  Solution()
#assert(solution.longestPalindrome("babad") == "bab")
#assert(solution.longestPalindrome("cbbd") == "bb")
assert(solution.longestPalindrome("aacabdkacaa") == "aca")
