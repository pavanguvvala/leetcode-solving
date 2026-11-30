class Solution:
    def isPalindrome(self, s: str) -> bool:
        l = [i.lower() for i in s if i.isalnum()]
        for i in range(len(l)):
            if l[i]!=l[len(l)-i-1] :
                return False
        return True