class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        n = len(nums)
        majority = None
        cnt = 0
        for i in range(n):
            if cnt == 0:
                majority = nums[i]
                cnt = 1
            elif majority == nums[i]:
                cnt += 1
            else :
                cnt -= 1
        return majority