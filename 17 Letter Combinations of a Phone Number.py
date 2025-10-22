"""
Given a string containing digits from 2-9 inclusive, return all possible letter combinations that the number could represent. Return the answer in any order.

A mapping of digits to letters (just like on the telephone buttons) is given below. Note that 1 does not map to any letters.
"""

class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        phoneMap = { 
            "2": ["a","b","c"],
            "3": ["d","e","f"],
            "4": ["g","h","i"],
            "5": ["j","k","l"],
            "6": ["m","n","o"],
            "7": ["p","q","r", "s"],
            "8": ["t","u","v"],
            "9": ["w","x","y", "z"]}
        
        answers = []
        for char in digits:
            possibleChars = phoneMap[char]
            if not answers:
                answers = possibleChars
                continue

            nextIterationAnswer = []
            for answer in answers:
                for option in possibleChars:
                    nextIterationAnswer.append(answer + option)
            answers = nextIterationAnswer
        
        return answers

solution = Solution()
print(f'letterCombinations(digits = "23") = {solution.letterCombinations(digits = "23")}; expected: ["ad","ae","af","bd","be","bf","cd","ce","cf"]')
print(f'letterCombinations(digits = "2") = {solution.letterCombinations(digits = "2")}; expected: ["a","b","c"]')
