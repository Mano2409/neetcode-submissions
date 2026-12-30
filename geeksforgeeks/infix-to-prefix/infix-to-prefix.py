class Solution:
    def priority(self,op):
        if op  in "^":
            return 3
        if op in "/*":
            return 2
        if op in "-+":
            return 1 
        return 0
    def infixToPrefix(self, s):
        s=s[::-1]
        ans=""
        for  i in s:
            if i =="(":
                ans+=")"
            elif  i ==")":
                ans+="("
            else:
                ans+=i
        Ans=""
        stack=[]
        for i in ans:
            if i.isalnum():
                Ans+=i
            elif  i =="(":
                stack.append(i)
            elif i ==")":
                while stack and stack[-1]!="(":
                    Ans+=stack.pop()
                stack.pop()
            else:
                while  stack and  (self.priority(stack[-1])> self.priority(i) or self.priority(stack[-1])== self.priority(i)and i=="^"):
                    Ans+=stack.pop()
                stack.append(i)
        while stack:
            Ans+=stack.pop()
        return Ans[::-1]
            
                