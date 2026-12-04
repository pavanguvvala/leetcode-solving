class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        minie = float('inf')
        flag = -1
        n = len(s)
        for i in range((n//2)+1):
            if s[i] == s[n-i-1] and i<minie:
                minie = i
                flag = 1
        if flag==1 :
            return minie
        return flag