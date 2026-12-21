class Solution:
    def maxDistance(self, position: list[int], m: int) -> int:
        position.sort()
        l,r=1,position[-1]-position[0]
        ans=float("inf")
        
        while l<=r:
            mid=(l+r)//2
            st=position[0]
            c=1
            for i in position[1:]:
                if i-st>=mid:
                    st=i
                    c+=1
                
                
            if c>=m:
                ans=mid
                l=mid+1
            else:
                r=mid-1
        return ans

