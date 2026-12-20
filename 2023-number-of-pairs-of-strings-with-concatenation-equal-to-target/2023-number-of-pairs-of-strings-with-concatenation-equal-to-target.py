class Solution:
    def numOfPairs(self, nums: list[str], target: str) -> int:
        from itertools import combinations
        c=0
        for i in combinations(range(len(nums)),2):
            if nums[i[0]]+nums[i[1]]==target:c+=1
            if nums[i[1]]+nums[i[0]]==target:c+=1
        return c