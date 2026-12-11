class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        probable = -1
        if nums[0] > target:
            return 0
        for i in range(len(nums)):
            if nums[i] == target:
                return i
            elif nums[i-1] < target and nums[i] > target:
                return i
        if probable == -1:
            return len(nums)