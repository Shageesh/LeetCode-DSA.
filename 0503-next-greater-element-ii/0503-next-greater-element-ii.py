class Solution:
    def nextGreaterElements(self, nums: List[int]) -> List[int]:

        n=len(nums)
        stack=[]
        ans=[-1]*n
        for i in range(n*2):
            ind=i%n
                     

            while stack and nums[stack[-1]]<nums[ind]:

                ans[stack[-1]]=nums[ind]
                stack.pop()

            if i<n:
                stack.append(ind)
        return ans