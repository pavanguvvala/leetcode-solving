class Solution:
    def halvesAreAlike(self, s: str) -> bool:
        s = s.lower()
        n = len(s)
        vow = ['a','e','i','o','u']
        cn1 = cn2 = 0
        for i in range(n//2):
            if s[i] in vow : cn1 += 1
            if s[n-i-1] in vow : cn2 += 1
        return cn1 == cn2
