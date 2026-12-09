# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if len(lists)==0:
            return None 
        if len(lists)==1:
            return lists[0]
        first=lists[0]
        for i in range(1,len(lists)):
            first=self.helper(first,lists[i])
        return first
    def helper(self,headA,headB):
        l1=headA
        l2=headB
        dummy=ListNode(0)
        curr=dummy
        while l1 is not None and l2 is not None:
            if l1.val<=l2.val:
                curr.next=l1
                curr=curr.next
                l1=l1.next
            else:
                curr.next=l2
                curr=curr.next
                l2=l2.next
            
        if l1 is not None:
            curr.next=l1
        if l2 is not None:
            curr.next =l2
        return dummy.next
        
               