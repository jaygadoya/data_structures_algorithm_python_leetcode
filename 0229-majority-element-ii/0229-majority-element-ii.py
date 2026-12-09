class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        hashContainer = {}
        n = len(nums)//3
        output = []
        for i in range(len(nums)):
            if nums[i] not in hashContainer:
                hashContainer[nums[i]] = 1
            else:
                hashContainer[nums[i]] += 1
        
        for key, value in hashContainer.items():
            if value > n:
                output.append(key)

        return output