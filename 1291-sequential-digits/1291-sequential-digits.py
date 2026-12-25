class Solution:
    def sequentialDigits(self, low: int, high: int) -> list[int]:
        n,N="123456789",[]
        for i in range(len(n)):
            for j in range(len(n)-i):
                c=int(n[j:j+i+1])
                if low<=c<=high:N.append(c)
        return N