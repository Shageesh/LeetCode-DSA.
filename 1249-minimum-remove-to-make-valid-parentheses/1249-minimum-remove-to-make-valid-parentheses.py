class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        n=len(s)
        stack=[]
        op=0
        cl=0
        ans=""
        for i in range(n):
            if s[i]=="(" or s[i]==")":
                if s[i]=="(":
                    op+=1
                    stack.append(s[i])
                elif s[i]==")" and op>cl:
                    cl+=1
                    stack.append(s[i])


            else:
                stack.append(s[i])
            
        print(stack)

        for i in stack[::-1]:
            if i=="(":
                if op>cl:
                    op-=1
                else:
                    ans+=i
            else:
                ans+=i
        
            
        return ans[::-1]

