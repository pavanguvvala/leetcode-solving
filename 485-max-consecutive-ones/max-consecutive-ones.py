class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        cn = 0
        maxie = -float('inf')
        for i in nums :
            if i == 1: cn+=1
            else : cn = 0
            if cn > maxie : 
                maxie = cn
        return maxie