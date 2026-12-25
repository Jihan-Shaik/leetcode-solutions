class Solution:
    def processQueries(self, queries: list[int], m: int) -> list[int]:
        p,r=[i for i in range(1,m+1)],[]
        for i in queries:
            r.append(p.index(i))
            p.remove(i)
            p.insert(0,i)
        return r