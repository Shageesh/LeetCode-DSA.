class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        l,r=max(weights),sum(weights)
        ans=0
        while l<=r:
            mid=(l+r)//2
            d=1
            t=0
            for i in weights:
            
                if t+i>mid:
                    t=i
                    d+=1
                else:
                    t+=i
            if d<=days:
                r=mid-1
                ans=mid
            else:
                l=mid+1
        return ans

            
