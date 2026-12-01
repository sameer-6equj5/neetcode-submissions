class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        x=set()
        n=len(s)
        if n<=1:
            return n
        i=0
        j=1
        ans=0
        x.add(s[i])
        while i<n and j<n:
            if s[j] not in x:
                x.add(s[j])
                j+=1
            else:
                ans=max(ans,len(x))
                while s[j] in x:
                    x.discard(s[i])
                    i+=1
                
        

        
        return max(ans,len(x))
                



            

        