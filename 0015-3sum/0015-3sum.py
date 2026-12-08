class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        prev = -10**5
        output = []
        for i in range(len(nums)-2):
            if nums[i] == prev:
                continue
            j = i + 1
            k = len(nums)-1

            while j < k:
                if nums[i] + nums[j] + nums[k] < 0:
                    j += 1
                elif nums[i] + nums[j] + nums[k] > 0:
                    k -= 1
                else:
                    ptr1 = nums[j]
                    ptr2 = nums[k]
                    output.append([nums[i],nums[j],nums[k]])
                    j += 1
                    k -= 1

                    while j < k:
                        if nums[j] == ptr1:
                            j += 1
                        else:
                            break
                    while j < k:
                        if nums[k] == ptr2:
                            k -= 1
                        else:
                            break
        
            prev = nums[i]
        return output
        