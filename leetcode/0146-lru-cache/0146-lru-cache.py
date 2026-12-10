

class Node:
    def __init__(self,key,val):
        self.key=key
        self.val=val
        self.prev=None
        self.next=None
class LRUCache:

    def __init__(self, capacity: int):
        self.capacity=capacity
        self.mpp={}
        self.head=Node(-1,-1)
        self.tail=Node(-1,-1)
        self.head.next=self.tail
        self.tail.prev=self.head


    def delete(self,node):
        back=node.prev
        front=node.next
        back.next=front
        front.prev=back
    def insert(self,node):
        front=self.head.next
        node.prev=self.head
        self.head.next=node
        node.next=front
        front.prev=node
        

    def get(self, key: int) -> int:
        if  key  not in self.mpp:
            return -1 
        node=self.mpp[key]
        self.delete(node)
        self.insert(node)
        return node.val
        

    def put(self, key: int, value: int) -> None:
        
        if key in self.mpp:
            node=self.mpp[key]
            node.val=value
            self.delete(node)
            self.insert(node)
        else:
            if len(self.mpp)==self.capacity:
                take=self.tail.prev
                self.mpp.pop(take.key,None)
                self.delete(take)
            node=Node(key,value)
            self.mpp[key]=node
            self.insert(node)

                

# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)