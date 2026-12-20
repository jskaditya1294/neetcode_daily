class Solution:
    def maxProfit(self, prices: List[int]) -> int:


        min1 = prices[0]
        max1 = 0
        diff = 0

        for i in range(1, len(prices)):

            if (min1 > prices[i]):
                min1 = prices[i]
            
            else:
                max1 = prices[i]

                diff = max(max1 - min1, diff)
        
        return diff
        