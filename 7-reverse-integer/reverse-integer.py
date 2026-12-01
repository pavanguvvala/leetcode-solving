class Solution:
    def reverse(self, x: int) -> int:
        INT_MIN = -2**31
        INT_MAX = 2**31 - 1
        sign = 1 if x>=1 else -1
        x = abs(x)
        res = 0
        while(x):
            dg = x%10
            if (res > INT_MAX//10 or (res == INT_MAX//10 and dg>7)):
                return 0
            res = res*10 + dg
            x//=10
        
        res = res*sign
        return res