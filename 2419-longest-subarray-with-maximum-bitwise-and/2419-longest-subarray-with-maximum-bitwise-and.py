class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        s,c,C=0,0,max(nums)
        for i in nums:
            if i==C: c,s=c+1,max(s,c+1)
            else: c=0
        return s