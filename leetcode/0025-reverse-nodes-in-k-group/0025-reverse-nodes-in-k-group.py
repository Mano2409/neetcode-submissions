class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:

        temp = head
        for i in range(k):
            if temp is None:
                return head
            temp = temp.next

        front = temp
        curr = head
        prev = None
        for i in range(k):
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        head.next = self.reverseKGroup(front, k)
        return prev