class Solution:
    def maxProfit(self, prices: list[int]) -> int:

        ## think about what the two specific cases need to be. iterate what when
        l = 0
        max_profit = 0
        for r in range(l,len(prices)):
            curr_price = prices[r] - prices[l]
            if prices[r] < prices[l]:
                l = r
            else: 
                max_profit = max(max_profit,curr_price)

        print(l)
        print(r)
        return max_profit

    def maxProfit(self, prices: list[int]) -> int:
        ## second idea, think specifically about the conditions when pointers need to move!
        l = 0
        r = len(prices) - 1

        max_profit = 0
        profits = set()

        
        for r in range(1,len(prices)):
            if prices[r] < prices[l]:
                l = r
            else:
                curr = prices[r] - prices[l]
                max_profit = max(max_profit,curr)

        return max_profit