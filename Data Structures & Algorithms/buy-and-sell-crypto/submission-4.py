class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) <= 1:
            return 0
        maxProfit = 0
        minDay = prices[0]
        for sell in prices:
            maxProfit = max(maxProfit, sell - minDay)
            minDay = min(minDay, sell)
        return maxProfit