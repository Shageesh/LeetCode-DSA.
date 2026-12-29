class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        if k>=len(num):
            return '0'
        stack=[]

        c=0

        for i in num:

            while stack and stack[-1]>i and c<k:
                c+=1
                stack.pop()
            stack.append(i)

            
        while stack and c<k:
            stack.pop()
            c+=1

        while stack and stack[0]=="0":
            stack.pop(0)
        

        return "".join(stack) if stack else "0"


        