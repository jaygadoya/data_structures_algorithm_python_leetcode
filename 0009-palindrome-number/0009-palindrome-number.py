class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        output = 0
        t = x

        while x > 0:
            temp = x%10
            print(temp)
            output = output*10
            output = output + temp
            x = x // 10
        
        if output == t:
            return True
        return False
        
        