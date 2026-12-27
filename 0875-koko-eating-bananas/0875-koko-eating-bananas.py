class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        low = 1
        high = self.maxValue(piles)

        while low <= high:
            mid = (low + high) // 2
            thresholdHour = 0
            for banana in range(len(piles)):
                temp = piles[banana]
                thresholdHour += math.ceil(temp/mid)
        
            if thresholdHour <= h:
                high = mid - 1
            elif thresholdHour >= h:
                low = mid + 1
        return low

    def maxValue(self,piles):
        maxi = float('-inf')
        for i in range(len(piles)):
            if piles[i] > maxi:
                maxi = piles[i]
        return maxi