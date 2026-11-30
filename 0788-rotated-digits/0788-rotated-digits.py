class Solution:
    def rotatedDigits(self, n: int) -> int:
        c=0
        for i in range(1,n+1):
            if set(str(i)).isdisjoint({"3","4","7"}) and not set(str(i)).issubset({"0","1","8"}): c+=1
        return c