class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        profit = 0 

        for x in range(len(prices)):
            for j in range(x+1, len(prices)):
                profit = max(profit, prices[j] - prices[x])

            
        return profit 