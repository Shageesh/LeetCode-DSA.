class Solution:
    def minimumTime(self, time: list[int], totalTrips: int) -> int:
        l,r=1,min(time)*totalTrips
        minn=r
        while l<=r:
            mid=(l+r)//2
            t=0
            for i in time:
                t+=mid//i

            if t>=totalTrips:
                minn=min(minn,mid)
                r=mid-1
            else:
                l=mid+1
        return minn

