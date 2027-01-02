import math


class Solution:
    def maximumPowerValue(self, n: int) -> int:
        MOD = 10**9 + 7

        if n <= 1:
            return 0 if n == 0 else 1
        if n == 2:
            return 1

        def score(x: int) -> float:
            return (n - x) * math.log(x)

        # Option A: binary search on neighbor slope (is going right uphill?)
        lo, hi = 1, n - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if score(mid) < score(mid + 1):
                lo = mid + 1
            else:
                hi = mid

        return pow(lo, n - lo, MOD)