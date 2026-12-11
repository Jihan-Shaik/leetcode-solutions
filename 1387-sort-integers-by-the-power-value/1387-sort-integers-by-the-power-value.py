class Solution:
    def getKth(self, lo: int, hi: int, k: int) -> int:
        def p(i):
            c=0
            while i!=1:
                i=i//2 if i%2==0 else i*3+1
                c+=1
            return c
        return sorted(range(lo,hi+1),key=p)[k-1]