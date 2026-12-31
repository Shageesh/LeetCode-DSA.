class Solution:
    def maxSumMinProduct(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0

        pre=[0]*(n+1)
        for i in range(n):
            pre[i+1]=pre[i]+nums[i]
        
        stack=[]

        pro=0
        maxx=0
        for i in range(n+1):

            while stack and (i==n or nums[stack[-1]]>=nums[i]):
                mid=stack.pop()

                l=stack[-1] if stack else -1
                r=i

                total=pre[r]-pre[l+1]

                pro=total*nums[mid]
                maxx=max(maxx,pro)
            if i < n:
                stack.append(i)
        return maxx% (10**9 + 7)