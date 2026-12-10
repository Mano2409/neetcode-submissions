""" Structure of Doubly Linked List Node
class Node:
    def __init__(self, val):
        self.data = val
        self.next = None
        self.prev = None
"""

class Solution:
    def reverse(self, head):
        # code here
        
        temp=head
        before=None
        while temp is not None:
            front=temp.next
            temp.next=before
            temp.prev=front
            before=temp
            temp=front
        return before