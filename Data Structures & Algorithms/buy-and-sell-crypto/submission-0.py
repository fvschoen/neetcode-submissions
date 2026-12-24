class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        max_profit = 0
        min_buy = prices[0]

        for sell in prices[1:]:
            if max(0, sell - min_buy) > max_profit:
                max_profit = sell - min_buy
            elif sell < min_buy:
                min_buy = sell
        return max_profit


