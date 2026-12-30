class Solution:
    def priority(self,op):
        if op =="^":
            return 3 
        if op=="/" or op =="*":
            return 2
        if op =="+" or op =="-":
            return 1
        else:
            return 0
    def infixToPostfix(self, s):
        stack=[]
        ans=""
        # code here
        for char  in s:
            if "A"<= char<="Z" or "a"<=char<="z" or "0"<=char<="9":
                ans+=char
                
            elif char=="(":
                stack.append(char)
            elif char==")":
                while stack and stack[-1]!="(":
                    ans+=stack.pop()
                stack.pop()
            else:
                while stack and  (self.priority(stack[-1])> self.priority(char) or self.priority(stack[-1])==self.priority(char) and char!="^"):
                    ans+=stack.pop()
                stack.append(char)
                
        while stack:
            ans+=stack.pop()
        return ans 
                
                
                