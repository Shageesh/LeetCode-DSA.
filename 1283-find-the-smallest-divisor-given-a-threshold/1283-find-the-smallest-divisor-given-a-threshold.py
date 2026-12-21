class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        l,r=1,sum(nums)
        minn=r
        while l<=r:
            mid=(l+r)//2
            t=0
            for i in nums:
                t+=math.ceil((i/mid))

            if t<=threshold:
                minn=min(minn,mid)
                r=mid-1
            else:
                l=mid+1
        return minn

