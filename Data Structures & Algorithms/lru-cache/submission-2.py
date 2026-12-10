class Node:
    def __init__(self,key,value) -> None:
        self.key=key
        self.value=value
        self.next=None
        self.prev=None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity=capacity
        self.mpp={}
        self.head=Node(-1,-1)
        self.tail=Node(-1,-1)
        self.head.next=self.tail
        self.tail.prev=self.head
    def insert(self,node):
        front=self.head.next
        self.head.next=node
        front.prev=node
        node.next=front
        node.prev=self.head
    def delete(self,node):
        back=node.prev
        front=node.next
        back.next=front
        front.prev=back
    
        

    def get(self, key: int) -> int:
        if key not in self.mpp:
            return -1 
        take=self.mpp[key]
        self.delete(take)
        self.insert(take)
        return take.value
        

    def put(self, key: int, value: int) -> None:
        if key in self.mpp:
            take=self.mpp[key]
            take.value=value
            self.delete(take)
            self.insert(take)
            
        else:
            if len(self.mpp)==self.capacity:
                take=self.tail.prev
                self.mpp.pop(take.key,None)
                self.delete(take)
            add=Node(key,value)
            self.mpp[key]=add
            self.insert(add)



        
