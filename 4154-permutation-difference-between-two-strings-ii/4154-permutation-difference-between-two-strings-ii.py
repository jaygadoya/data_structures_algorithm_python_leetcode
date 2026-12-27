class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        # Define a hashmap to store the key value pair of t
        hC = {}
        storeC = {}
        # Iterate over the t and put it in the hashmap
        for chars in range(len(t)):
            if t[chars] not in hC:
                hC[t[chars]] = [chars]
            else:
                hC[t[chars]].append(chars)

        # Now iterate over the s and get the total sum

        totalSum = 0
        for i in range(len(s)):
            if s[i] not in storeC:
                storeC[s[i]] = 0
            else:
                storeC[s[i]] += 1
            indx = storeC[s[i]]
            tVal = (i - hC[s[i]][indx])
            if tVal < 0:
                tVal = -1*tVal
            totalSum = totalSum + tVal

        return totalSum

        # The solution can also be solved by using queue
        # However using queue was giving TLE, so need to use list
                