class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left=0
        right=0
        n=len(s)
        ans=0
        d=[0 for i in range(26)]
        maxf=0
        while right<n:
            x=s[right]
            d[ord(x)-ord('A')]+=1
            maxf=max(maxf,d[ord(x)-ord('A')])
            if (right-left+1)-maxf>k:
                d[ord(s[left])-ord('A')]-=1
                left+=1
                right+=1
            else:
                ans=max(ans,right-left+1)
                right+=1
        
        return ans
