class Solution:
    def preToPost(self, s):
        # Code here
        stack=[]
        s=s[::-1]
        for i in s:
            if i.isalnum():
                stack.append(i)
            elif  i in  "^*-+%/":
                right=stack.pop()
                left=stack.pop()
                combine=right+left+i
                stack.append(combine)
        ans=stack.pop()
        return ans