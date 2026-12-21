class Solution:
    def resultsArray(self, nums: List[int], k: int) -> List[int]:
        N=[]
        for i in range(len(nums)-k+1):
            n=nums[i:i+k]
            N.append(max(n))if all(n[j+1]==n[j]+1 for j in range(k-1))else N.append(-1)
        return N