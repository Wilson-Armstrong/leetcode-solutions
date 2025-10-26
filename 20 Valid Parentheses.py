"""
Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid.

An input string is valid if:

1. Open brackets must be closed by the same type of brackets.
2. Open brackets must be closed in the correct order.
3. Every close bracket has a corresponding open bracket of the same type.
"""

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for char in s:
            if char in ["(", "[", "{"]:
                stack.append(char)
            elif char in [")", "]", "}"]:
                if not stack:
                    return False
                lastOpen = stack[-1]
                if char == ")":
                    if lastOpen == "(":
                        stack.pop()
                    else:
                        return False
                elif char == "]":
                    if lastOpen == "[":
                        stack.pop()
                    else:
                        return False
                elif char == "}":
                    if lastOpen == "{":
                        stack.pop()
                    else:
                        return False
        
        if stack:
            return False
        else:
            return True

solution = Solution()

print(f'In: "()"; Expect: true; Out: {solution.isValid("()")}')
print(f'In: "()[]{{}}"; Expect: true; Out: {solution.isValid("()[]{{}}")}')
print(f'In: "(]"; Expect: false; Out: {solution.isValid("(]")}')
print(f'In: "([])"; Expect: true; Out: {solution.isValid("([])")}')
print(f'In: "([)]"; Expect: false; Out: {solution.isValid("([)]")}')
