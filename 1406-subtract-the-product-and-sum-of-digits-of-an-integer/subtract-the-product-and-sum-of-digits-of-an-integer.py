class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        prod = 1
        sumie = 0
        while(n>0):
            dg = n%10
            prod *= dg
            sumie += dg
            n//=10
        return prod - sumie