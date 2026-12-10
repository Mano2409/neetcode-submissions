# Structure of the doubly linked list Node 
# class Node:
#     def __init__(self, x):
#         self.data = x
#         self.next = None
#         self.prev = None

class Solution:
    def deleteAllOccurOfX(self, head, x):
        # code here
        back=None 
        temp=head
        while temp is not None:
            if temp.data==x:
                back=temp.prev
                front=temp.next
                if back is None:
                    head=head.next
                    if front is not None:
                        front.prev=back
                        
                    
                else:
                    back.next=front 
                    if front is not None:
                        front.prev=back
           
            temp=temp.next
        return head
                    
                    
                    
    