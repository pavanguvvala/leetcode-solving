from math import log10
class Solution:
    def alternateDigitSum(self, n: int) -> int:
        sum = 0
        sign = 1
        totdg = int(log10(n)+1)
        if totdg % 2 == 0:
            sign = -1
        while (n) :
            dg = n%10
            sum += sign * dg
            sign *= -1
            n //= 10
        return sum

