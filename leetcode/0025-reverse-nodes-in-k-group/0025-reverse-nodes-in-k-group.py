# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        dummy=ListNode(0,head)
        curr=dummy
        count=0
        while curr is not None:
            curr=curr.next

            if curr is None:
                return head
            count+=1
           
            if k==count:
                break
        temp=head
        
        if curr.next is not None:
            curr_after = curr.next
        else:
            curr_after = None
        curr=head
        prev=None
        while curr!=curr_after:
            front=curr.next
            curr.next=prev
            prev=curr
            curr=front
        temp.next=self.reverseKGroup(curr_after,k)
        return prev