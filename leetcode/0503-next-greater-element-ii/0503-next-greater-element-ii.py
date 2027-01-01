class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        stack=[]
        n=len(nums)

        ans=[0]*len(nums)
        for i in range(2*len(nums)-1,-1,-1):
            index=i%len(nums)
            while stack and stack[-1]<=nums[index]:
                stack.pop()
            if i < n:
                if len(stack)==0:
                    ans[index]=-1
                else:
                    ans[index]=stack[-1]
            stack.append(nums[index])
        return ans 
            