class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        totalRate = 0

        while totalRate <= t and x <= 100:
            if x < 70:
                totalRate = fastRate + totalRate
            elif x <= 100:
                totalRate = slowRate + totalRate

            if totalRate <= t:
                x += 1
        if x >= 100:
            return 100
        return x
        