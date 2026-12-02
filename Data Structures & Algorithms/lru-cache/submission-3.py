class dubbly:
    def __init__(self,key,val):
        self.key=key
        self.val=val
        self.next=None
        self.prev=None

class LRUCache:


    def __init__(self, capacity: int):
        self.capacity=capacity
        self.left=dubbly(0,0)
        self.right=dubbly(0,0)
        self.cache={}

        self.left.next=self.right
        self.right.prev=self.left

    def remove(self,node):
        left_node=node.prev
        right_node=node.next

        left_node.next=right_node
        right_node.prev=left_node
        


    
    def insert(self,node):
        right_node=self.left.next
        self.left.next=node
        node.prev=self.left
        node.next=right_node
        right_node.prev=node
        

    def get(self, key: int) -> int:
        if key in self.cache:
            node=self.cache[key]
            self.remove(node)
            self.insert(node)
            return self.cache[key].val
        else:
            return -1
        

        

    def put(self, key: int, value: int) -> None:
        newnode=dubbly(key,value)
        if key in self.cache:
            self.remove(self.cache[key])
        self.cache[key]=newnode
        self.insert(newnode)

        if len(self.cache)>self.capacity:
            node=self.right.prev
            key=node.key
            self.remove(node)
            del self.cache[key]

        
            
            
            

        
