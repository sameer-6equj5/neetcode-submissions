class Solution:
    def dailyTemperatures(self, temp: List[int]) -> List[int]:
        msd=[]
        ans=[0 for i in temp]
        for ind,t in enumerate(temp):
            while msd and msd[-1][-1]<t:
                i,n=msd.pop()
                ans[i]=ind-i

            msd.append((ind,t))
        
        return ans

        