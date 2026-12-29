class Solution:
    def minLength(self, s: str) -> int:
        n=len(s)

        stack=[]
        minn=float("inf")
        for i in range(n):
            print(stack)
            if stack and (stack[-1]+s[i]=="AB" or stack[-1]+s[i]=="CD"):
                stack.pop()
            else:
                stack.append(s[i])
        return len(stack)


        