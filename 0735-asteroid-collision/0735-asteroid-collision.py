class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:

        stack=[]
        n=len(asteroids)

        for i in asteroids:
            while stack and i<0 and stack[-1]>0:
                if abs(i)>stack[-1]:
                    stack.pop()
                    continue
                elif stack[-1]==abs(i):
                    stack.pop()
                
                break
            else:
                stack.append(i)

        return stack
        