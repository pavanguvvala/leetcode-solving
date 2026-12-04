from collections import Counter
class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        c = Counter(nums)
        n = len(nums)
        for i in range(n+1):
            if c.get(i,0) == 0:
                return i