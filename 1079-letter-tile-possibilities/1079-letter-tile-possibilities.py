class Solution:
    def numTilePossibilities(self, tiles: str) -> int:
        from itertools import permutations
        return len(set(j for i in range(1,len(tiles)+1)for j in permutations(tiles,i)))