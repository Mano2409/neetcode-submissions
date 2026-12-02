class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        if left == right:
            return head

        dummy = ListNode(0, head)
        prev = dummy
        count = 0
        while count != left - 1:
            prev = prev.next
            count += 1

        left_side = prev.next
        move = right - left
        right_side = left_side
        for i in range(move):
            right_side = right_side.next
        end = right_side.next

        previous = None
        temp = left_side
        counter = 0
        while counter != move + 1:
            front = temp.next
            temp.next = previous
            previous = temp
            temp = front
            counter += 1

        prev.next = previous
        left_side.next = end
        return dummy.next