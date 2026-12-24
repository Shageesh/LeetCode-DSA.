class Solution:
    def maxConsecutiveAnswers(self, answerKey: str, k: int) -> int:
        
        ans=[0,0]
        n=len(answerKey)
        maxx=0
        l=0
        
        fans=0
        for i in range(n):
            if answerKey[i]=="T":
                ans[0]+=1
                
            else:
                ans[1]+=1
            maxx=max(ans)
            print(maxx,ans)

            while i-l+1>maxx+k:
                if answerKey[l]=="T":
                    ans[0]-=1
                else:
                    ans[1]-=1
                l+=1
            
            fans=max(fans,i-l+1)
        return fans
            

        



            