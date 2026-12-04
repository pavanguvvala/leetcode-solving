from collections import Counter
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        n = len(nums)
        freq = 0
        for i in nums:
            if i == 0:
                freq+=1
        for i in range(freq):
            for j in range(n-1-i):
                if nums[j] == 0 and nums[j+1] != 0 :
                    nums[j+1],nums[j] = nums[j], nums[j+1]
        
            
        