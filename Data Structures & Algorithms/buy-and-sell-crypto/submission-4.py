class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0       # buy day
        right = 1      # sell day
        max_profit = 0

        while right < len(prices):
            # profitable window: record it
            if prices[left] < prices[right]:
                max_profit = max(max_profit, prices[right] - prices[left])
            # found a cheaper buy day: move the left edge up to it
            else:
                left = right

            right += 1   # always expand the window

        return max_profit
        