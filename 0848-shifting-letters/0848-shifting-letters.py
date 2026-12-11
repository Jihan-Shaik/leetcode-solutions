class Solution:
    def shiftingLetters(self, s: str, shifts: list[int]) -> str:
        S,c="",0
        for i in range(len(s)-1,-1,-1):
            c+=shifts[i]
            S+=chr(((ord(s[i])+c-97)%26)+97)
        return S[::-1]