class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        dic={}
     
        stack=[]
        for i in range(len(nums2)-1,-1,-1):
            while stack and stack[-1]<=nums2[i]:
                stack.pop()
            if len(stack)==0:
                dic[nums2[i]]=-1
            else:
                dic[nums2[i]]=stack[-1]
            stack.append(nums2[i])   
        ans=[]
        for x in  nums1:
            ans.append(dic[x])
        return ans 