class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        # if  k==1:
        #     return sum(nums)
        # if k>=len(nums):
        #     return max(nums)

        l,r=max(nums),sum(nums)
        ans=0
        while l<=r:
            mid=(l+r)//2

            sub=1
            t=0
            for i in nums:
                if t+i>mid:
                    sub+=1
                    t=i
                else:
                    t+=i
            if sub<=k:
                ans=mid
                r=mid-1
            else:
                l=mid+1
        return ans

    
    