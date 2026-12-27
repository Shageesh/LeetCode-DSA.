class Solution:
    def decodeString(self, s: str) -> str:

        stack=[]
        ch=""
        ans=""
        num=0
        for i in  s:
            
            if i.isdigit():
                num=num*10+int(i)
            elif i=="[":
                stack.append((num,ch))
                ch=""
                num=0
            elif i=="]":
                p,pre=stack.pop()
                ch=pre+p*ch
            else:
                ch+=i
            
        
        return ch