class Solution:
    def commonFactors(self, a: int, b: int) -> int:
        minie = min(a,b)
        cn = 1
        for i in range(2,minie + 1):
            if a%i == 0 and b%i == 0 :
                cn +=1
        return cn