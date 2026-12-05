from collections import Counter
class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        allowed = set(allowed)
        cn = 0
        for i in words:
            comp = set(i)
            if comp.issubset(allowed):
                cn += 1
        return cn