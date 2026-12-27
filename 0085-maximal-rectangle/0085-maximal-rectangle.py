class Solution:
    def maximalRectangle(self, matrix: list[list[str]]) -> int:
        row=len(matrix)
        col=len(matrix[0])
        dp=[[0]*col for i in range(row)]
        maxx=0
        
        for i in range(row):
            
            for j in range(col):
                if matrix[i][j]=="1":
                    if j==0:
                        dp[i][j]=1
                    else:
                        dp[i][j]=dp[i][j-1]+1

                k=i-1
                wit = dp[i][j]
                hei= 1
                maxx = max(maxx, wit)

                while k>=0 and dp[k][j]>0:
                    wit=min(wit,dp[k][j])
                    hei+=1

                    maxx=max(maxx,wit*hei)
                    k-=1
                
        return maxx

        