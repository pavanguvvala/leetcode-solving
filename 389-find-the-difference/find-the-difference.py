from collections import Counter
class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        c = Counter(s)
        c1 = Counter(t)
        for key,value in c1.items():
            if c[key] == 0 or c1[key] > c[key]:
                return key