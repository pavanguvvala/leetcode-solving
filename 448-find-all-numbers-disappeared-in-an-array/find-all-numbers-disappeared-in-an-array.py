from collections import Counter
class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        n = len(nums)
        c = Counter(nums)
        l = []
        for i in range(1,n+1):
            if c[i] == 0 :
                l.append(i)
        return l