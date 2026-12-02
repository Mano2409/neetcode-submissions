# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        dummy=ListNode(0,head)
        prev=dummy
        count=0
        while  count!=left-1:
            prev=prev.next
            count+=1
        left_side=prev.next
        end=left_side
        previous=None
        temp=left_side
        move=right-left
        counter=0
        while counter!=move+1:
            front=temp.next
            temp.next=previous
            previous=temp
            temp=front
            counter+=1
        prev.next=previous 
        left_side.next=temp
        return dummy.next
