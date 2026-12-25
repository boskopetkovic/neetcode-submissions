class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) <= 1:
            return 0
        minDay = prices[0]
        maxProfit = 0
        for price in prices:
            minDay = min(minDay, price)
            profit = price - minDay
            maxProfit = max(maxProfit, profit)
        return maxProfit