class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        counter = 0
        candidate = None
        for i in range(len(nums)):
            if counter == 0:
                candidate = nums[i]
                counter += 1
            elif candidate == nums[i]:
                counter += 1
            else:
                counter -= 1
        return candidate
