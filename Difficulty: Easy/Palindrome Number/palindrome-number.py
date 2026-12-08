class Solution:
    def isPalindrome(self, n):
		# code here
		if n>=0:
		    string=str(n)
		else:
		    string=str(abs(n))
		if len(string)==1:
		    return True
		return self.helper(string,0,len(string)-1)
	def helper(self,string,l,r):
	    if l>=r:
	        return True
	    if string[l]!=string[r]:
	        return False
	    return self.helper(string,l+1,r-1)