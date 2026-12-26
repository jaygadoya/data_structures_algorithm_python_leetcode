import math
class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        low = 1
        high = self.findMax(nums)
        ans = -1

        while low <= high:
            mid = (low + high) // 2
            total = self.totalSum(nums,mid)

            if total <= threshold:
                ans = mid
                high = mid - 1
            else:
                low = mid + 1

        return ans


    def findMax(self,nums):
        maximum = float('-inf')
        for i in range(len(nums)):
            if nums[i] > maximum:
                maximum = nums[i]

        return maximum

    def totalSum(self,nums,mid):
        sum = 0
        for i in range(len(nums)):
            n = nums[i] / mid
            sum = sum + math.ceil(n)

        return sum
        