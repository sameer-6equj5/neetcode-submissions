class Solution:
    def isValid(self, s: str) -> bool:
        x=[]
        closed=')}]'
        match={'}':'{',']':'[',')':'('}
        for i in s:
            if i in closed:
                if not x or x[-1]!=match[i]:
                    return False
                else:
                    x.pop()
            else:
                x.append(i)
        
        return not x
        