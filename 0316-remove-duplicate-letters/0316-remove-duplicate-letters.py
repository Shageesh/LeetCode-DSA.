class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        

        fr={}
        stack=[]
        n=len(s)
        se=set()
        for ind,i in enumerate(s):
            fr[i]=ind

        for i in range(n):
            if s[i] in se:
                continue
    
            while stack and stack[-1]>s[i] and fr[stack[-1]]>i:
                se.remove(stack[-1])
                stack.pop()
                

            
            se.add(s[i])
            stack.append(s[i])
        return "".join(stack)
        