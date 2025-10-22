class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        answers = []
        answerSet = set()
        nums.sort()
        
        for i in range(0, len(nums) - 2):
            left = i + 1
            right = len(nums) - 1
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                if total == 0:
                    numAnswers = len(answerSet)
                    answerSet.add((nums[i], nums[left], nums[right]))
                    if len(answerSet) > numAnswers:
                        answers.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
                elif total < 0:
                    left += 1
                else:
                    right -= 1

        return answers

sol = Solution()
nums = [-1,0,1,2,-1,-4,-2,-3,3,0,4]
print(sol.threeSum(nums))