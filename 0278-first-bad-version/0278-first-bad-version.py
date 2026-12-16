# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
      
        l = 1
        r = n
        ans=0
        while l<r:
            mid=(l+r)//2

            res=isBadVersion(mid)

            if res==True:
                r=mid
                ans=mid
            elif res==False:
                l=mid+1
        return l