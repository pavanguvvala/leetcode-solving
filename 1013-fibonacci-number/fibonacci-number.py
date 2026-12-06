class Solution:
    def fib(self, n: int) -> int:
        first = 0
        sec = 1
        if n <= 1 : return n
        cn = 2
        target = None
        while (cn <= n):
            target  = first + sec
            first = sec
            sec = target
            cn += 1
        return target
            