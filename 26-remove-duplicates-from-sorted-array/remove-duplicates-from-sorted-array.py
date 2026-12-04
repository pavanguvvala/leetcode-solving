from collections import Counter
class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        c = Counter(nums)
        l = [keys for keys in c.keys()]
        l.sort()
        i = 0
        while(i<len(l)):
            nums[i] = l[i]
            i+=1
        return len(l)