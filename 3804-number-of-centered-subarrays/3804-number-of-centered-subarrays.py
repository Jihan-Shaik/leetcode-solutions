class Solution:
    def centeredSubarrays(self, nums: List[int]) -> int:
        c=0
        for i in range(len(nums)):
            s=0
            for j in range(i,len(nums)):
                s+=nums[j]
                if s in nums[i:j+1]:c+=1
        return c