''' structure of linked list Node
class Node:
    def __init__(self, data):   # data -> value stored in node
        self.data = data
        self.next = None
'''
class Solution:
    def addOne(self,head):
        # code here
        temp=head
        head,carry=self.add(temp,0)
        if carry!=0:
            front=Node(carry)
            front.next=head
            head=front
        return head
    def add(self,a,b):
        if a is None :
            return None,1 
        last,carry=self.add(a.next,0)
        total=a.data+carry
        new=Node(total%10)
        new.next=last
      
        carry=total//10
        return new,carry
        
        