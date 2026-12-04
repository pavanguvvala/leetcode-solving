class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        n = len(nums)
        sum = 0
        maxie = -float('inf')
        for i in range(n):
            sum += nums[i]
            if sum > maxie : maxie = sum
            if sum<0 : sum = 0
        return maxie