class Solution:
    def removeDuplicates(self, headRef):
        temp = headRef
        while temp is not None:
            front = temp.next
            while front is not None and front.data == temp.data:
                front = front.next
            if front is not None:
                front.prev = temp
                temp.next = front
            else:
                temp.next = front
            temp = temp.next
        return headRef