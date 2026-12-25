class Solution:
    def countRatioSubarrays(self, nums: list[int], a: int, b: int) -> int:
        c=0
        for i in range(len(nums)):
            x,y=0,0
            for j in range(i,len(nums)):
                x,y=x+(nums[j]%2==0),y+(nums[j]%2!=0)
                if y>0 and x/y<=a/b:c+=1
        return c