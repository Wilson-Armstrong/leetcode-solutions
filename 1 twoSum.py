class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        for i in range(len(nums)):
            try:
                j = nums.index(target - nums[i])
                if (i != j):
                    return [i, j]
            except ValueError:
                continue



solution = Solution()
result = solution.twoSum([3,2,4], 6)               
print(result)
