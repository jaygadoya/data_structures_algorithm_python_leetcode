class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        ele1 = float('-inf')
        ele2 = float('-inf')
        cnt1 = 0
        cnt2 = 0
        maxi = len(nums)//3

        for i in range(len(nums)):
            if cnt1 == 0 and nums[i] != ele2:
                ele1 = nums[i]
                cnt1 += 1
            elif cnt2 == 0 and nums[i] != ele1:
                ele2 = nums[i]
                cnt2 += 1
            elif ele1 == nums[i]:
                cnt1 += 1
            elif ele2 == nums[i]:
                cnt2 += 1
            else:
                cnt1 -= 1
                cnt2 -= 1
            
        cnt1 = 0
        cnt2 = 0
        
        for j in range(len(nums)):
            if nums[j] == ele1:
                cnt1 += 1
            elif nums[j] == ele2:
                cnt2 += 1

        temp = []
        if cnt1 > maxi:
            temp.append(ele1)
        if cnt2 > maxi:
            temp.append(ele2)
            
        return temp
