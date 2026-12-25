class Solution:
    def numSteps(self, s: str) -> int:
        S,c=int(s,2),0
        while S!=1:
            S=S//2 if S%2==0 else S+1
            c+=1
        return c