class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_val=prices[0]
        max_val=0
        max_profit=0
        profit=0
        for i in prices:
            if i<min_val:
                min_val=i
            elif i>max_val:
                max_val=i
            profit=max_val-min_val
            if profit>max_profit:
                max_profit=profit
            profit=0
            max_val=0
        return max_profit