class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        if len(nums) == 0:
            return 0
        if len(nums) == 1:
            return 1
        
        dp = [1] * len(nums)

        numloops = 0
        for i in range(len(nums)):
            for j in range(i):
                numloops += 1
                if nums[i] > nums[j]:
                    if dp[i] <= dp[j]:
                        dp[i] = dp[j] + 1

        print(numloops)
        return max(dp)

sol = Solution()
print(sol.lengthOfLIS([5,6,7,8,9,0,10,1,11,2,3,4,5,6,7,8,9]))

        
