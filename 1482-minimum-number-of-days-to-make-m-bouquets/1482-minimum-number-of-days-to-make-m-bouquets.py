class Solution:
    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
        n=len(bloomDay)
        l=m*k
        if n<l:
            return -1
       
        
     
        
            
        

        l = min(bloomDay)
        r = max(bloomDay)
        while l<r:
            mid=(l+r)//2

            flo=0
            bok=0

            for i in bloomDay:
                if i<=mid:
                    flo+=1
                    if flo == k:
                        bok += 1
                        flo = 0
                else:
                    flo=0
            

            if bok>=m:
                r=mid
            else:
                l=mid+1
        return l




        
