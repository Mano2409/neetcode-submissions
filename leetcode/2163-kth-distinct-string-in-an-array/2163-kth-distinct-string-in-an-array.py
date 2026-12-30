class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        dic={}
        for  i in  arr:
            dic[i]=dic.get(i,0)+1
     
       
        count=0
        ans=""
        for i,j in dic.items() :
            if j==1:
                count+=1
                if count==k:
                    ans=i
        return ans
        

