class Solution:
    def postToInfix(self, s):
        # code here
        stack=[]
        for i in s:
            if i.isalnum():
                stack.append(i)
            elif i in  "+-%/*^":
                right=stack.pop()
                left=stack.pop()
                combine=("("+left+i+right+")") 
                stack.append(combine)
        return stack.pop()
