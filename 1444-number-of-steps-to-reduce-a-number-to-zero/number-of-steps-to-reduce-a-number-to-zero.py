class Solution:
    def numberOfSteps(self, num: int) -> int:
        cn = 0
        while(num>0) :
            if num%2 == 0: num //= 2
            else : num -=1
            cn +=1
        return cn