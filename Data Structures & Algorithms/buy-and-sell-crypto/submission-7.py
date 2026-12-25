class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) <= 1:
            return 0
        minDay = prices[0]
        maxProfit = 0
        for day in prices:
            profit = day - minDay
            maxProfit = max(profit, maxProfit)
            minDay = min(day, minDay)
        return maxProfit