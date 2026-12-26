class Solution:
    def canSeePersonsCount(self, heights: list[int]) -> list[int]:
        
        stack=[]
        
        n=len(heights)
        ans=[0]*n
        for i in range(n):
            print()
            while stack and heights[stack[-1]]<heights[i]:
                ans[stack[-1]]+=1
                stack.pop()
            if stack:
                ans[stack[-1]]+=1
            
            stack.append(i)
        return ans