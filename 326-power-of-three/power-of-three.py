class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        if n < 1 : return False
        return (pow(3,19) % n == 0)