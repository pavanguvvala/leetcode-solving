class Solution:
    def passThePillow(self, n: int, time: int) -> int:
        cn = 0
        i = 1
        while(cn<time):
            if i == n: flag = 0
            if i == 1: flag = 1
            if flag : i += 1
            else : i -= 1
            cn += 1
            print(i,cn)
        return i