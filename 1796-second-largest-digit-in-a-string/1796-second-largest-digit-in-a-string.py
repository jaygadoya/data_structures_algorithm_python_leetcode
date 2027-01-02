class Solution:
    def secondHighest(self, s: str) -> int:
        secondLargest = -1
        first = -1
        for i in range(len(s)):
            if ord(s[i]) >= 97:
                continue
            elif int(s[i]) >= 0 and int(s[i]) <= 9:
                if int(s[i]) > first:
                    secondLargest = first
                    first = int(s[i])
                elif int(s[i]) < first and int(s[i]) > secondLargest:
                    secondLargest = int(s[i])
        return secondLargest