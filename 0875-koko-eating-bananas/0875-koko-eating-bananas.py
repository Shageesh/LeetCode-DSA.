class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        l,r=1,max(piles)
        ans=0
        while l<=r:
            mid=(l+r)//2

            ho=0
            for i in piles:
                ho+=(i+mid-1)//mid
            
            if ho<=h:
                ans=mid
                r=mid-1
            else:
                l=mid+1
        return ans