class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        left = 0
        result = 0

        for right in range(n):
            if prices[right] < prices[left]:
                left = right
            result = max(prices[right]-prices[left], result)


        
        return result
                


