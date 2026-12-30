class Solution:
    def preToInfix(self, s):
        # code here
        
        s=s[::-1]
        stack=[]
        for i in s:
            if i.isalnum():
                stack.append(i)
            elif i  in "/%^-+*":
                right=stack.pop()
                left=stack.pop()
                combine=("("+right+i+left+")") 
                stack.append(combine)
        return stack.pop()