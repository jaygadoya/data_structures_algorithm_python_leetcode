class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        hC = {}
        for i in range(len(nums)):
            if nums[i] not in hC:
                hC[nums[i]] = 1
            else:
                hC[nums[i]] += 1

        sum = 0
        for key, value in hC.items():
            sum = sum + (value-1)

        return sum