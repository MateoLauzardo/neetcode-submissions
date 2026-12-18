class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        max_profit = 0 

        for x in range(len(prices)):
            for y in range(x+1, len(prices)):
                max_profit = max(max_profit, prices[y] - prices[x])

        return max_profit 









        