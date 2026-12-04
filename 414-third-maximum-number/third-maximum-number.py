class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        nums = set(nums)
        nums = list(nums)
        nums.sort(reverse = True)
        if len(nums) < 3 : return nums[0]
        return nums[2]