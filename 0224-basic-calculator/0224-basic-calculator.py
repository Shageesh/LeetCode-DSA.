class Solution:
    def calculate(self, s: str) -> int:
        
        ans=0
        def solve(i):
            n=len(s)
            num=0
            sig=1
            ans=0
            while i<n :
                print(ans)
                if s[i].isdigit():
                    num=10*num+int(s[i])
                elif s[i]=="+":
                    ans+=num*sig
                    num=0
                    sig=1
                elif s[i]=="-":
                    ans+=num*sig
                    num=0
                    sig=-1
                elif s[i]=="(":
                    nn,i=solve(i+1)
                    ans+=nn*sig
                    num=0
                    continue

                elif s[i]==")":
                    ans+=num*sig
                    return ans,i+1
                i+=1
            ans+=num*sig
            return ans,i


        return solve(0)[0]