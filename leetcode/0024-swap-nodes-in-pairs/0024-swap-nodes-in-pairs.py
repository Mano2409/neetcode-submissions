# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        if head is None :
            return None 
        if head.next is None:
            return head
        
    
        dummy=ListNode(0,head)
        curr=dummy
        count=0
        while   curr is not None:
            curr=curr.next
            if curr is None:
                return head
            count+=1
            if count==2:
                break
        if curr.next is not None:
            after=curr.next
        else:
            after=None
        temp=head
        prev=None
        while temp!=after:
            front=temp.next
            temp.next=prev
            prev=temp
            temp=front
        head.next =self.swapPairs(after)
        return  prev
        
        