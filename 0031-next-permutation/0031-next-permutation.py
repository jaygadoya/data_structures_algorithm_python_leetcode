class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        # Find the dip or the longest prefix of array

        indx = -1
        for i in range(n-2,-1,-1):
            if nums[i] < nums[i+1]:
                indx = i
                break
        
        if indx == -1:
            j = 0
            k = n-1
            while j < k:
                nums[j], nums[k] = nums[k], nums[j]
                j += 1
                k -= 1
            return

        for l in range(n-1,indx-1,-1):
            if nums[l] > nums[indx]:
                nums[l], nums[indx] = nums[indx], nums[l]
                break
        
        o = indx+1
        p = n-1
        while o < p:
            nums[o], nums[p] = nums[p], nums[o]
            o += 1
            p -= 1
        

        

        