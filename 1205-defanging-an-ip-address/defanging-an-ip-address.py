class Solution:
    def defangIPaddr(self, address: str) -> str:
        l = str(address)
        l = ["[.]" if i == "." else i for i in l]
        ans = "".join(l)
        return ans