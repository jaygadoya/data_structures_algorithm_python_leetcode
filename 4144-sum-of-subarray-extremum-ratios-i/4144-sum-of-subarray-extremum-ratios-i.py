class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        sum = 0
        for i in range(len(nums)):
            highest = nums[i]
            lowest = nums[i]
            for j in range(i,len(nums)):
                if nums[j] <= lowest:
                    lowest = nums[j]
                if highest >= nums[j]:
                    val = (highest/lowest)
                    sum += val
                else:
                    highest = nums[j]
                    val = (highest/lowest)
                    sum += val
                
        return sum*1.00000