class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        n = len(nums)
        maxie = -float('inf')
        pref = suf = 1
        for i in range(n):
            pref *= nums[i]
            suf *= nums[n-i-1]
            maxie = max(maxie,pref,suf)
            if pref == 0: pref = 1
            if suf == 0 : suf = 1
        return maxie