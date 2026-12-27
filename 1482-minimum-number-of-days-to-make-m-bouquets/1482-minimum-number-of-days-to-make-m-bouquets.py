class Solution:
    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
        low = 0
        high = self.maxValue(bloomDay)
        ans = -1

        while low <= high:
            mid = (low + high) // 2
            trailingCounter = 0
            trcBouqet = 0
            for i in range(len(bloomDay)):
                if bloomDay[i] <= mid:
                    trailingCounter += 1
                else:
                    trailingCounter = 0

                if trailingCounter == k:
                    trailingCounter = 0
                    trcBouqet += 1

            if trcBouqet < m:
                low = mid + 1
            else:
                ans = mid
                high = mid - 1
        return ans



    def maxValue(self,nums):
        maxi = float('-inf')
        for i in range(len(nums)):
            if nums[i] > maxi:
                maxi = nums[i]
        return maxi