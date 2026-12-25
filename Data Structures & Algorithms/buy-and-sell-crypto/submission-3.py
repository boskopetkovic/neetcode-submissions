class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) <= 1:
            return 0
        maxProfit = 0
        back = len(prices) - 1
        while back >= 0:
            for front in range(0, back):
                profit = prices[back] - prices[front]
                maxProfit = max(profit, maxProfit)
            back -= 1
        return maxProfit