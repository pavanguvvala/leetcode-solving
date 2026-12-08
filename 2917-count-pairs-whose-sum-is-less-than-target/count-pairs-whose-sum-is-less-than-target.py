class Solution:
    def countPairs(self, nums: List[int], target: int) -> int:
        nums.sort()
        cn = 0
        left = 0
        n = len(nums)
        right = n - 1
        while(left<right):
            sumie = nums[left] + nums[right]
            if sumie < target :
                cn += right - left
                left +=1
            else :
                right -= 1
        return cn
