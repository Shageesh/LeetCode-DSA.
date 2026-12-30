class Solution:
    def longestWPI(self, hours: list[int]) -> int:
        n=len(hours)
        pre=[0]*(n+1)
        stack=[]

        for i in range(n):
            pre[i+1]=pre[i]+(1 if hours[i]>8 else -1)
        print(pre)

        c=0
        maxx=0
        for j in range(n+1):
            if not stack or pre[stack[-1]]>pre[j]:
                stack.append(j)
        print(stack)

        for i in range(n,-1,-1):

            while stack and pre[stack[-1]]<pre[i]:
                b=stack.pop()
                maxx=max(maxx,i-b)
        return maxx
        