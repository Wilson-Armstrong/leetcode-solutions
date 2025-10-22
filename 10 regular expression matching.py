class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        # This is a backtracking solution, using recursion to check each character in the string against the pattern.
        # The pattern is a string of characters and special characters.
        # The special characters are:
        #   * - matches zero or more of the previous character
        #   . - matches any single character

        # Base case: if pattern is empty, string must also be empty
        if len(p) == 0:
            return len(s) == 0
        
        # Base case: if pattern has only one character
        if len(p) == 1:
            return (len(s) == 1 and 
                   (p[0] == s[0] or p[0] == "."))
        
        # Case: next character in pattern is not '*'
        if p[1] != "*":
            # Current characters must match and rest must match
            return (len(s) > 0 and 
                   (p[0] == s[0] or p[0] == ".") and 
                   self.isMatch(s[1:], p[1:]))
        
        # Case: next character in pattern is '*'
        # Either skip the '*' pattern (match zero occurrences)
        # OR match one occurrence and continue
        return (self.isMatch(s, p[2:]) or 
               (len(s) > 0 and 
                (p[0] == s[0] or p[0] == ".") and 
                self.isMatch(s[1:], p)))
        
solution = Solution()
assert(solution.isMatch("aa", "a") == False)
assert(solution.isMatch("aa", "a*") == True)
assert(solution.isMatch("ab", ".*") == True)