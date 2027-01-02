class Solution:
    def scoresSum(self, nums: list[int]) -> int:
        
        sum = 0
        for i in range(len(nums)):
            val = str(nums[i])
            hC = {}
            for j in range(len(val)):
                if int(val[j]) not in hC:
                    hC[int(val[j])] = 1
                else:
                    hC[int(val[j])] += 1

        
            for key, value in hC.items():
                
                if value != 1:
                    sum += (key*value)
        return sum
                
        