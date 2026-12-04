class Solution:
    def countSubstrings(self, s: str) -> int:
        c=[]
        for i in range(len(s)):
            for j in range(i,len(s)):
                p=s[i:j+1]
                if p==p[::-1]: c.append(p)
        return len(c)