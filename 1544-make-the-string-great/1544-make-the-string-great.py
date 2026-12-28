class Solution:
    def makeGood(self, s: str) -> str:
        stack=[]
        stack.append(s[0])
        n=len(s)

        for i in range(1,n):
            if stack:
                k=s[i].lower()
                l=stack[-1].lower()
                if s[i]!=stack[-1] and (stack[-1]==k or l==s[i]):
                    stack.pop()
                else:
                    stack.append(s[i])
            else:
                stack.append(s[i])
            print(stack)
        
        return ''.join(stack)


