class Solution:
    def topKFrequent(self, words: list[str], k: int) -> list[str]:
        return sorted(sorted(set(words)),key=lambda x:words.count(x),reverse=True)[:k]