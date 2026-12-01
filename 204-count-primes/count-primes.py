from math import sqrt
class Solution:
    def countPrimes(self, n: int) -> int:
        if n<2 : return 0
        prime = [1]*(n+1)
        prime[0] = prime[1] = 0
        for i in range(2,int(sqrt(n))+1):
            if prime[i]:
                for j in range(i*i,n+1,i):
                    prime[j] = 0
        cn = 0
        for i in range(2,n):
            if (prime[i]):
                cn+=1
        return cn
