from collections import defaultdict
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        d = defaultdict(int)
        n = len(nums)
        for i in range(n):   
            dif = target - nums[i]
            if dif in d  :
                print(d)
                return [d[dif],i]
            d[nums[i]] = i
        
            