# Note: This is a lazy, slow solution. A better attempt would utilize hashmaps of pairSum: (index1, index2)
class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        answers = []
        nums.sort()
        numIterations = 0

        for i0 in range(0, len(nums) - 3):
            numIterations += 1
            sum0 = nums[i0]
            print(f"\tnums[i0]: {nums[i0]}, sum: {sum0}")

            for i1 in range(i0 + 1, len(nums) - 2):
                numIterations += 1
                sum1 = sum0 + nums[i1]
                print(f"\t\tnums[i1]: {nums[i1]}, sum: {sum1}")

                for i2 in range(i1 + 1, len(nums) - 1):
                    numIterations += 1
                    sum2 = sum1 + nums[i2]
                    print(f"\t\t\tnums[i2]: {nums[i2]}, sum: {sum2}")

                    remainder = target - sum2
                    if remainder in nums[i2 + 1 : ]:
                        print("\t\t\t\tPass")
                        if [nums[i0], nums[i1], nums[i2], remainder] not in answers:
                            answers.append([nums[i0], nums[i1], nums[i2], remainder])
                    else:
                        print("\t\t\t\tFail")
        print(f"numIterations: {numIterations}")
        return answers
    
nums = [-1,0,1,2,-1,-4]
target = -1
sol = Solution()
print(sol.fourSum(nums, target))