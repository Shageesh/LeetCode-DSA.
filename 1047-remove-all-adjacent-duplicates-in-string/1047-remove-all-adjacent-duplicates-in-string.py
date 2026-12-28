class Solution:
    def removeDuplicates(self, s: str) -> str:

        stack=[]
        n=len(s)

        for i in range(n):
            if stack:
                if stack[-1]==s[i]:
                    stack.pop()
                else:
                    stack.append(s[i])
            else:
                stack.append(s[i])
        return "".join(stack)
