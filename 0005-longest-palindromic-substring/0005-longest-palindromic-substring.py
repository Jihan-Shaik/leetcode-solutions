class Solution:
    def longestPalindrome(self, s: str) -> str:
        c,n=0,[]
        for i in range(len(s)):
            for j in range(i,len(s)):
                S=s[i:j+1]
                if S==S[::-1]: n.append(S)
        return max(n,key=lambda i:len(i))