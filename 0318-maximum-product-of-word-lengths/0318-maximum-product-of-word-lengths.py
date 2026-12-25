class Solution:
    def maxProduct(self, words: list[str]) -> int:
        c=0
        for i in range(len(words)-1):
            for j in range(i+1,len(words)):
                if set(words[i]).isdisjoint(set(words[j])): c=max(len(words[i])*len(words[j]),c)
        return c