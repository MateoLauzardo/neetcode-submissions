class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        total_profit = 0 

        lowest_day = prices[0]


        for price in prices: 
            
            # keep tracking of lowest number 
            if price < lowest_day:
                lowest_day = price 

            total_profit = max(total_profit, price - lowest_day)

        
        return total_profit 