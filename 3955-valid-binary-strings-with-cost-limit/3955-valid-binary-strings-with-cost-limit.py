class Solution:
    def generateValidStrings(self, n: int, k: int) -> list[str]:
        from itertools import product
        N=[]
        def valid(i):
            c=0
            for j in range(len(i)-1):
                if i[j]=="1":
                    if i[j]==i[j+1]:return False
                    c+=j
            return True if c+(len(i)-1)*int(i[-1]=="1")<=k else False
        for i in product("01",repeat=n):
            if valid(i):N.append("".join(i))
        return N