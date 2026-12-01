# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        dummy=ListNode(0)
        curr=dummy
        l1=list1
        l2=list2
        while l1 is not None and  l2 is not None:
            if l1.val<=l2.val:
                curr.next=ListNode(l1.val)
                curr=curr.next
                l1=l1.next
    
            elif l2.val<=l1.val:
                curr.next=ListNode(l2.val)
                l2=l2.next
                curr=curr.next
        if l1 is not None:
            while l1 is not None:
                curr.next=ListNode(l1.val)
                curr=curr.next
                l1=l1.next
        if l2 is not None :
            while l2 is not None:
                curr.next=ListNode(l2.val)
                curr=curr.next
                l2=l2.next
        return dummy.next




