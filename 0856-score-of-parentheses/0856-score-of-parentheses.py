class Solution:
    def scoreOfParentheses(self, s: str) -> int:
        

        n=len(s)
        stack=[0]
        for i in range(n):
            if s[i]=="(":

                stack.append(0)
            else:
                k=stack.pop()

                if s[i-1]=="(":
                    stack[-1]+=1
                else:
                    stack[-1]+=k*2
        return stack[0]
