from collections import Counter
class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        cn = 0
        for i in words:
            comp = set(i)
            if comp.issubset(set(allowed)):
                cn += 1
        return cn