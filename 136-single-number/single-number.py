class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        d = {}
        for i in nums:
            d[i] = d.get(i,0) + 1
        for keys in d.keys():
            if d[keys]<2: return keys