class Solution:
    def nextLargerElement(self, arr):
        # code here
        stack=[]
        ans=[0]*len(arr)
        for i in range(len(arr)-1,-1,-1):
            while stack and stack[-1]<=arr[i]:
                stack.pop()
            if len(stack)==0:
                ans[i]=-1
            else:
                ans[i]=stack[-1]
            stack.append(arr[i])
        return ans