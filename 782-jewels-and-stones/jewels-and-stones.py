from collections import defaultdict
class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        d = defaultdict(int)
        for i in stones:
            d[i]+=1
        sumie = 0
        for i in jewels:
            sumie+=d.get(i,0)
        return sumie
