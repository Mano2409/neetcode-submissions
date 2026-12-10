# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        lengthA=1
        headA=l1
        headB=l2
        
        while headA is not None:
            headA=headA.next
            lengthA+=1
        lengthB=1
        while headB is not None:
            headB=headB.next
            lengthB+=1
        k=0
        if lengthA>lengthB:
            k=lengthA-lengthB
            newhead=l2
            
        elif lengthB>lengthA:
            k=lengthB-lengthA
            newhead=l1
            
        for i in range(k):
            zero=ListNode(0)
            zero.next=newhead
            newhead=zero
        if lengthA>lengthB:
            l2=newhead
        elif lengthB>lengthA:
            l1=newhead    
    
        head,carry=self.add(l1,l2)
        if carry != 0:
            first = ListNode(carry)
            first.next = head
            head = first
        return head


    def add(self,a,b):
        if a is None:
            return None,0
        nextnode,carry=self.add(a.next,b.next)
        total=a.val+b.val+carry
        new=ListNode(total%10)
        new.next=nextnode
        carry=total//10
        return new,carry


          
        

