class Solution:
    def numWaterBottles(self, numBottles: int, numExchange: int) -> int:
        remain = empty = maxie = 0
        while(numBottles+remain >= numExchange):
            maxie += numBottles
            empty = numBottles + remain
            remain = empty%numExchange
            numBottles = (empty - remain) // numExchange
        return maxie+numBottles
