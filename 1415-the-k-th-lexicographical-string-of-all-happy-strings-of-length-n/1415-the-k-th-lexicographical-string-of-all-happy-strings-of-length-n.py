class Solution:
    def getHappyString(self, n: int, k: int) -> str:
        from itertools import product
        s=sorted("".join(i) for i in product("abc",repeat=n)if"aa"not in"".join(i)and"bb"not in"".join(i)and"cc"not in"".join(i))
        return s[k-1] if len(s)>=k else""