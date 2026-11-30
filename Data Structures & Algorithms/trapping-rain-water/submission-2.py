class Solution:
    def trap(self, height: List[int]) -> int:
        water=0
        n=len(height)
        for ind,i in enumerate(height):
            left=0
            right=0
            j=0
            while j<ind:
                left=max(left,height[j])
                j+=1
            j=ind+1
            while j<n:
                right=max(right,height[j])
                j+=1
            x=min(left,right)-i
            water+=max(0,x)
        
        return water
        


        