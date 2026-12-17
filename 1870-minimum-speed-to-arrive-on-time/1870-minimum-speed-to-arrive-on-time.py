class Solution:
    def minSpeedOnTime(self, dist: list[int], hour: float) -> int:
        l,r=1,10**7
        ans=-1
        while l<=r:
            mid=(l+r)//2

            h=0
            t=0
            for i in dist[:-1]:
                
                h+=math.ceil(i/mid)
            h+=dist[-1]/mid

            if h>hour:
                l=mid+1
            else:
                ans=mid
                r=mid-1
        return ans

