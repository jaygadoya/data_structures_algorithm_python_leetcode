class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        j = len(s)-1
        counter = 0
        while True:
            if j < 0:
                break
            if s[j] == " " and counter != 0:
                break
            elif s[j] == " ":
                j -= 1
            elif s[j] != " ":
                counter += 1
                j-=1
        return counter
            

        