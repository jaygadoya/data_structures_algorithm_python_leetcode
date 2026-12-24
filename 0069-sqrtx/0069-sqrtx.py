class Solution:
    def mySqrt(self, x: int) -> int:
        ans = 1
        i = 1
        j = x
        if x == 0:
            return 0

        while i <= j:
            mid = (i + j) // 2
            if mid*mid <= x:
                ans = mid
                i = mid + 1
            else:
                j = mid - 1
        
        return ans
        