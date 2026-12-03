# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        dummy=ListNode(0,head)
        slow=dummy
        fast=dummy
        while fast is not None and fast.next is not None:
            slow=slow.next
            fast=fast.next.next
        
        middle=slow.next
        temp=middle
        prev=None
        while temp is not None:
            front=temp.next
            temp.next=prev
            prev=temp
            temp=front
        temp=head
        new=prev
        maximum=0
        while  new is not None:
            Sum=temp.val+new.val
            maximum=max(maximum,Sum)
            temp=temp.next
            new=new.next
        return maximum
        