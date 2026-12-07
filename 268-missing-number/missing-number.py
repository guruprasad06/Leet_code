class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        l=len(nums)
        for i in range(0,l+1):
            if i not in nums:
                return i
    