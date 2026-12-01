class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mx=0
        n=len(prices)
        for i in range(n):
            for j in range(i+1,n):
                mx=max(prices[j]-prices[i],mx)
        
        return mx
        