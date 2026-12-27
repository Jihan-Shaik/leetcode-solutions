class Solution:
    def findDifferentBinaryString(self, nums: list[str]) -> str:
        from itertools import combinations_with_replacement
        for i in combinations_with_replacement("01",len(nums)):
            s="".join(i)
            if s not in nums: return s