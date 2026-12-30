class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mini = prices[0]
        profit = 0
        for n in prices:
            if mini > n:
                mini = n
                continue
            if n - mini > profit:
                profit = n - mini

        return profit
