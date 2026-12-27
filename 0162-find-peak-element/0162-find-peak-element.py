class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return 0
        for i in range(len(nums)):
            if i == 0 and nums[i] > nums[i+1]:
                peak = i
            elif i == len(nums)-1 and nums[i] > nums[i-1]:
                peak = i
            elif nums[i] > nums[i-1] and nums[i] > nums[i + 1]:
                peak = i
        
        return peak
      