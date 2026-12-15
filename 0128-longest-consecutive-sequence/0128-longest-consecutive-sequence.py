class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        s = set()
        longest = 1
        if len(nums) == 0:
            return 0
        for i in range(len(nums)):
            s.add(nums[i])

        for ele in s:
            if ele - 1 not in s:
                currCnt = 0
                x = ele
                while x in s:
                    currCnt += 1
                    x += 1
                longest = max(currCnt,longest)

        return longest