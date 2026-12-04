from collections import Counter
class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        c = Counter(nums)
        for i in c.keys():
            if c[i]<2 : return i