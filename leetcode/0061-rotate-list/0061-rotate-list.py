# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if head is None:
            return head 
        length=1
        temp=head
        while temp.next is not None:
            temp=temp.next
            length+=1
        tail=temp
        r=k%length
        if r==0:
            return head
        else:
            k=r
        last=tail
        newtail=head 

        for i in range(length-k-1):
            newtail=newtail.next
        newhead=newtail.next
        newtail.next=None
        tail.next=head
        return newhead
        