class Solution:
    def kthSmallestPrimeFraction(self, arr: list[int], k: int) -> list[int]:
        n=[]
        for i in range(len(arr)-1):
            for j in range(i+1,len(arr)):n.append([arr[i],arr[j]])
        return sorted(n,key=lambda x:x[0]/x[1])[k-1]