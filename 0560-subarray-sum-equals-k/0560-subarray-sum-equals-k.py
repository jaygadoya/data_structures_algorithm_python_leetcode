class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        hC = {0:1}
        prefixSum = 0
        cnt = 0

        for i in range(len(nums)):
            prefixSum += nums[i]
            if (prefixSum - k) in hC:
                cnt += hC[prefixSum-k]
            
            if prefixSum not in hC:
                hC[prefixSum] = 1
            else:
                hC[prefixSum] += 1
        
        return cnt
        