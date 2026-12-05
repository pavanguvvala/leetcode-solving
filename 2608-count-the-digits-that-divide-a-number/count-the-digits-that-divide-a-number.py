class Solution:
    def countDigits(self, num: int) -> int:
        copy = num
        cn = 0
        while (copy) :
            dg = copy%10
            if num%dg == 0 : cn += 1
            copy //= 10
        return cn