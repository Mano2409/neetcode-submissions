''' Structure of Doubly Linked List Node
class Node:
	def __init__(self, data):
		self.data = data
		self.next = None
		self.prev = None

'''
class Solution:
    def insertAtPos(self, head, p, x):
        # Code Here
        temp=head
        count=0
        while count!=p :
            if temp is not None:
                temp=temp.next
                count+=1
            else:
                break
        new=Node(x)
        if temp.next is not None:
            front=temp.next
            temp.next=new
            new.next=front
            front.prev=new
            new.prev=temp
            return head
        else:
            front=None
            temp.next=new
            new.next=front
            new.prev=temp
            return head
        