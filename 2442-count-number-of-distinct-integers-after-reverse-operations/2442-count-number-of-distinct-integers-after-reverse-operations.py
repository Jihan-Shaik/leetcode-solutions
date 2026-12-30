class Solution:
    def countDistinctIntegers(self, nums: list[int]) -> int:
        for i in range(len(nums)):nums.append(int(str(nums[i])[::-1].lstrip("0")))
        return len(set(nums))