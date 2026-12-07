class Solution:
    def totalMoney(self, n: int) -> int:
        sum = 0
        cn = 1
        money = 1
        for i in range(1,n+1):
            if i>1 and (i-1) % 7 == 0 :
                cn += 1
                money = cn
            sum += money
            money += 1
        return sum