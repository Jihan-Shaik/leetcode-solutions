class Solution:
    def sumOfPrimesInRange(self, n: int) -> int:
        def p(n):
            if n==1:return False
            for i in range(2,int(n**0.5)+1):
                if n%i==0:return False
            return True
        r,s=int(str(n)[::-1].lstrip('0')),0
        for i in range(min(n,r),max(n,r)+1):s+=i*p(i)
        return s