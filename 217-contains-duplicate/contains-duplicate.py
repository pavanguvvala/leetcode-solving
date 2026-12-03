from collections import Counter
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        c = Counter(nums)
        print(c)
        for i in c.values():
            if i>1: return True
        return False