"""
Given an integer array nums of length n and an integer target, find three integers in nums such that the sum is closest to target.

Return the sum of the three integers.

You may assume that each input would have exactly one solution.
"""

class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()

        closestSum = nums[0] + nums[1] + nums[2]
        #print(f"closestSum = {closestSum}")
        if closestSum == target:
            return closestSum

        for i in range(0, len(nums) - 2):
            left = i + 1
            right = len(nums) - 1
            while left < right:
                #print(f"values: {nums[i]}, {nums[left]}, {nums[right]}")
                total = nums[i] + nums[left] + nums[right]
                #print(total)
                if total == target:
                    #print("Hi")
                    return total
                elif abs(total - target) < abs(closestSum - target):
                    closestSum = total
                    #print(f"\tclosestSum = {closestSum}, {nums[i]} + {nums[left]} + {nums[right]}")
                    
                if total < target:
                    left += 1
                else:
                    right -= 1

        return closestSum

solution = Solution()
print(f"threeSumClosest(nums = [-1,2,1,-4], target = 1) = {solution.threeSumClosest(nums = [-1,2,1,-4], target = 1)}, expect: 2")
print(f"threeSumClosest(nums = [0,0,0], target = 1) = {solution.threeSumClosest(nums = [0,0,0], target = 1)}, expect: 0")
print(f"threeSumClosest(nums = [2,3,8,9,10], target = 16) = {solution.threeSumClosest(nums = [2,3,8,9,10], target = 16)}, expect: 15")
print(f"threeSumClosest(nums = [-100,-98,-2,-1], target = -101) = {solution.threeSumClosest(nums = [-100,-98,-2,-1], target = -101)}, expect: -101")
print(f"threeSumClosest(nums = [1,3,4,7,8,9], target = 15) = {solution.threeSumClosest(nums = [1,3,4,7,8,9], target = 15)}, expect: 15")
print(f"threeSumClosest(nums = [-84,92,26,19,-7,9,42,-51,8,30,-100,-13,-38], target = 78) = {solution.threeSumClosest(nums = [-84,92,26,19,-7,9,42,-51,8,30,-100,-13,-38], target = 78)}, expect: 77")
