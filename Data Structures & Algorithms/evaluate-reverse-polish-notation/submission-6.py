class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        oprs='*+/-'
        s=[]
        for t in tokens:
            if t in oprs:
                y,x=s.pop(),s.pop()
                if t=='+':
                    res=int(y)+int(x)
                elif t=='*':
                    res=int(y)*int(x)
                elif t=='-':
                    res=int(x)-int(y)
                else:
                    res=int(x)/int(y)
                    if res<0:
                        res=math.ceil(res)
                    else:
                        res=math.floor(res)
                s.append(str(res))
            
            else:
                s.append(t)
            
        
        return int(s.pop())
        