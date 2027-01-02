class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack=[]

        for   i in  asteroids:
            alive=True

            while stack and  stack[-1]>0 and    i <0 :
                if stack[-1]==abs(i):
                    stack.pop()
                    alive=False
                    break
                elif stack[-1]>abs(i):
                    alive=False
                    break
                else:
                    stack.pop()
            if alive:
                stack.append(i)
        return stack



        