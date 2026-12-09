class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        nums.sort()
        mid=len(nums)//2
        return nums[mid]
