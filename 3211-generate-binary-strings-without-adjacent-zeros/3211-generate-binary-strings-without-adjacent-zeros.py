class Solution:
    def validStrings(self, n: int) -> List[str]:
        from itertools import product
        return ["".join(i) for i in product("01",repeat=n) if "00" not in "".join(i)]