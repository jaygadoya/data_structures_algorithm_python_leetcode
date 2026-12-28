class Solution:
    def findKthPositive(self, arr: list[int], k: int) -> int:
             # Your code goes here
        counter = 0
        s = set()
        # Add all the elements to the hash set
        for i in range(len(arr)):
            s.add(arr[i])

        maxi = len(arr) + k

        for j in range(1,maxi+1):
            if j not in s:
                counter += 1

            if counter == k:
                return j
        return counter + k


    # def maxValue(self,arr):
    #     maxi = float('-inf')
    #     for i in range(len(arr)):
    #         if arr[i] > maxi:
    #             maxi = arr[i]
    #     return 
        