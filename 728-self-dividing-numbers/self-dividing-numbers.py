class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> list[int]:
        ans = []
        for i in range(left,right+1):
            if i < 9 :
                ans.append(i)
                continue
            ind = i
            flag = 1
            while(i) :
                dg = i % 10
                if dg == 0 or ind % dg != 0:
                    flag = 0
                    break
                i //= 10
            if flag :
                ans.append(ind)
        return ans