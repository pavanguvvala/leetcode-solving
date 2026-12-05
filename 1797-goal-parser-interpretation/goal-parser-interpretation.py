class Solution:
    def interpret(self, command: str) -> str:
        l = []
        n = len(command)
        i = 0
        while(i<=n-1):
            print(i)
            if command[i] == "G" :
                l.append("G")
                i += 1
            elif command[i] == "(" and command[i+1] == ")":
                l.append("o")
                i += 2
            else :
                l.append("al")
                i += 4
        return "".join(l)