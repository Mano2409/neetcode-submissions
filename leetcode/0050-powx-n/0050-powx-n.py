class Solution:
    def myPow(self, x: float, n: int) -> float:
        negative=n<0
        exp=abs(n)
        ans=self.helper(x,exp,1)
        if negative:
            return 1/ans
        return ans
    def helper(self,x,n,ans):
        if n==0:
            return ans
        if n%2!=0:
            ans*=x
        return self.helper(x*x,n//2,ans)