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

