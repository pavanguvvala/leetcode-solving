class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        n = len(nums)
        el1 = el2 = None
        cn1 = cn2 = 0
        for i in range(n):
            if cn1 == 0 and nums[i] != el2:
                cn1 = 1
                el1 = nums[i]
            elif cn2 == 0 and nums[i] != el1 :
                cn2 = 1
                el2 = nums[i]
            elif el1 == nums[i] :
                cn1 += 1
            elif el2 == nums[i] :
                cn2 += 1
            else :
                cn1 -= 1
                cn2 -= 1
        cn1 = cn2 = 0
        l = []
        for i in range(n):
            if el1 == nums[i]: cn1 += 1
            if el2 == nums[i]: cn2 += 1
        if cn1 > n//3 : l.append(el1)
        if cn2 > n//3 : l.append(el2)
        return l