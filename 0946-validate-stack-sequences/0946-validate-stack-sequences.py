class Solution:
    def validateStackSequences(self, pushed: list[int], popped: list[int]) -> bool:
        
        n=len(pushed)
        np=n
        i=j=0
        stack=[]

        while i<n and j<np:
            stack.append(pushed[i])

            i+=1
            while stack and popped[j]==stack[-1]:
                stack.pop()
                j+=1
            print(stack)
        return True if not stack else False