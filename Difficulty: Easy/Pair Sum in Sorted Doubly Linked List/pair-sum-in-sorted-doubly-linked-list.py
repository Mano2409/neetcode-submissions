# Structure of Doubly Linked List Node
'''
class Node:
    def __init__(self, val):
        self.data = val
        self.next = None
        self.prev = None
'''

class Solution:
    def givenSumPairs(self, head, target):
        # code here
        arr=[]
        temp=head 
        while temp.next is not None:
            temp=temp.next
        right=temp
        left=head
        while left.data< right.data :
            sum=left.data+right.data
            if sum==target:
                arr.append([left.data,right.data])
                left=left.next
                right=right.prev
            elif sum<target:
                left=left.next
            else:
                right=right.prev
        return arr
        