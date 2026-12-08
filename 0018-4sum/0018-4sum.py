class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        output = []
        nums.sort()
        for i in range(len(nums)-3):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            for l in range(i+1,len(nums)-2):
                if l > (i+1) and  nums[l] == nums[l-1]:
                    continue
                j = l + 1
                k = len(nums)-1

                while j < k:
                    if nums[i] + nums[j] + nums[k] + nums[l] < target:
                        j += 1
                    elif nums[i] + nums[j] + nums[k] + nums[l] > target:
                        k -= 1
                    else:
                        ptr1 = nums[j]
                        ptr2 = nums[k]
                        output.append([nums[i],nums[l],nums[j],nums[k]])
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
                    
        return output
        