class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        hC = {}

        for i in range(len(word)):
            if word[i] not in hC:
                hC[word[i]] = 1
            else:
                hC[word[i]] += 1

        sum = 0
        flag = True
        iter = 0
        for j in range(len(chars)):
            if chars[j] in hC and flag == True:
                if hC[chars[j]] >= limits[iter]:
                    sum += limits[iter]
                else:
                    sum += hC[chars[j]]

                flag = False
            elif chars[j] in hC and flag == False:
                if hC[chars[j]] >= limits[iter]:
                    sum += limits[iter]
                else:
                    sum += hC[chars[j]]
            iter += 1

        return sum