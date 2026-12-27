class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        values = self.lowHigh(weights)
        low = values[0]
        high = values[1]
        ans = -1

        while low <= high:
            mid = (low + high) // 2
            trailingSum = 0
            dayCount = 0

            for i in range(len(weights)):
                trailingSum += weights[i]

                if trailingSum == mid:
                    dayCount += 1
                    trailingSum = 0
                elif trailingSum > mid:
                    trailingSum = weights[i]
                    dayCount += 1
            
            if trailingSum <= mid and trailingSum != 0:
                dayCount += 1

            if dayCount == days:
                ans = mid
                high = mid - 1
            elif dayCount < days:
                high = mid - 1
            else:
                low = mid + 1

        return low

    
    def lowHigh(self,weights):
        low = float('-inf')
        high = 0
        for i in range(len(weights)):
            if weights[i] > low:
                low = weights[i]

            high += weights[i]

        return [low,high]