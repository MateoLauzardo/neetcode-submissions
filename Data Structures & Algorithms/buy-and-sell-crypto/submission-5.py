class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        lowest_day = prices[0]
        max_profit = 0 

        for price in prices: 
            
            if price < lowest_day:
                lowest_day = price 

            max_profit = max(max_profit, price - lowest_day)

        
        return max_profit 



        