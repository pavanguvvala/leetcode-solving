class Solution:
    def countMatches(self, items: list[list[str]], ruleKey: str, ruleValue: str) -> int:
        cn = 0
        for i in items:
            if ruleKey == "type" and ruleValue == i[0]:
                cn+=1
            elif ruleKey == "color" and ruleValue == i[1] :
                cn+=1
            elif ruleKey == "name" and ruleValue == i[2] :
                cn+=1
        return cn