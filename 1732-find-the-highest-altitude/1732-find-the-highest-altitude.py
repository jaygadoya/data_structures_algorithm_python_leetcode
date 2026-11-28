class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        current = 0
        prefix = 0
        for i in range(len(gain)):
            prefix = prefix + gain[i]
            if prefix >= current:
                current = prefix
        return current
        