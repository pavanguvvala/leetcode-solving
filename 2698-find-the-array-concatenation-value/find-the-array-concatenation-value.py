class Solution:
    def findTheArrayConcVal(self, nums: List[int]) -> int:
        n = len(nums)
        res = 0
        for i in range(n//2):
            first = str(nums[i])
            sec = str(nums[n-i-1])
            print(first+sec)
            res += int(first+sec)
        if n%2!=0 :
            res += nums[n//2]
        return res