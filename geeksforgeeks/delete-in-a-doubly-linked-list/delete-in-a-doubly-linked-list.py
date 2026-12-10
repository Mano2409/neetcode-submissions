""" Structure of a Doubly Linked List Node
class Node:
    def __init__(self, d):
        self.data = d
        self.prev = None
        self.next = None
"""

class Solution:
    def delPos(self, head, k):
        # code here
        
        if  head is None:
            return None 
        if k==1:
            if head.next is not None:
                front=head.next
                front.prev=None
             
            return head.next
        temp=head
        count=1
        while count!=k:
            if temp is not None:
                temp=temp.next
                count+=1
            else:
                break
        delete=temp
        if delete is not None:
            back=delete.prev
            front=delete.next
            if front is not None:
                back.next=front
                front.prev=back
                delete.next=None
                delete.prev=None
                return head
            else:
                back.next=front
                delete.next=None
                delete.prev=None
                return  head
    
            