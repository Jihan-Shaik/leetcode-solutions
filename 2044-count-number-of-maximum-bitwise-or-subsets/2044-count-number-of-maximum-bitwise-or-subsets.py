class Solution:
    def countMaxOrSubsets(self, nums: list[int]) -> int:
        from itertools import combinations
        c,C,n=0,0,[]
        def mb(j):
            c=0
            for i in j: c|=i
            return c
        for i in range(1,len(nums)+1):
            for j in combinations(nums,i): 
                n.append(j)
                c=max(c,mb(j))
        for i in n:
            if mb(i)==c: C+=1
        return C