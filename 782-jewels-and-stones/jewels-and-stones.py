from collections import Counter
class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        c = Counter(stones)
        sumie = 0
        for i in jewels:
            sumie+=c[i]
        return sumie