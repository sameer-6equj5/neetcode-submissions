class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n=len(s)
        ans=0
        for i in range(n):
            x=''
            for j in range(i,i+27):
                if j>=n:
                    ans=max(ans,len(x))
                    break
                if s[j] not in x:
                    x+=s[j]
                else:
                    ans=max(ans,len(x))
                    break
        
        return ans

