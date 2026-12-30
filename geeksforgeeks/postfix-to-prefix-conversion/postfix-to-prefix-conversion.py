class Solution:
    def postToPre(self, s):
        # Code here
        stack=[]
        for i in s:
            if i.isalnum():
                stack.append(i)
            elif i in "^*-+*%/":
                right=stack.pop()
                left=stack.pop()
                combine=i+left+right
                stack.append(combine)
        return stack.pop()