return False 
        stack=[]
        for char in s:
            if char=="[" or char=="{" or char=="(":
                stack.append(char)
        
        if len(s)%2!=0:
class Solution:
    def isValid(self, s: str) -> bool: