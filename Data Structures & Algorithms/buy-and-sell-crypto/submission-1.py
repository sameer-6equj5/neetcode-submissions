class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mx=0
        n=len(prices)
        post_max=[]
        j=-1
        while -j<=n:
            post_max.append(mx)
            mx=max(mx,prices[j])
            j-=1
        post_max=post_max[::-1]
        mx=0
        for i in range(n):
            mx=max(mx,post_max[i]-prices[i])
        
        return mx
        