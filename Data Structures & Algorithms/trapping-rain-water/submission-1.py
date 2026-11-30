class Solution:
    def trap(self, h: List[int]) -> int:
        mx=0
        j=-1
        n=len(h)
        smax=[]
        while -j<=n:
            smax.append(mx)
            mx=max(mx,h[j])
            j-=1
        smax=smax[::-1]

        mx=0
        water=0

        for ind,i in enumerate(h):
            
            water+=max(0,min(mx,smax[ind])-i)
            mx=max(mx,i)
            
        
        return water






        