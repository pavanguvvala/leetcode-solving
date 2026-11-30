from math import sqrt
class Solution:
    def checkPerfectNumber(self, num: int) -> bool:
        sum = 0
        for i in range(1,int(sqrt(num))+1):
            if num%i == 0 :
                if num//i != i :
                    sum+= i + num//i
                else :
                    sum+= i
        if sum-num == num :
            return True
        return False
