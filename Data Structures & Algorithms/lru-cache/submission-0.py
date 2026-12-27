
# we had to CREATE this as this allows FOR o(1) remove node, add node, and find oldest node  
class Node:
    def __init__(self, key, value, prev=None, next=None):
        self.key = key
        self.value = value
        self.prev = None  
        self.next = None



class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.hashmap = {}              # key -> node

        self.left = Node(0, 0)         # left.next = oldest
        self.right = Node(0, 0)        # right.prev = newest


        self.left.next = self.right # so left is oldest 
        self.right.prev = self.left # right is newest 


    # unhook a node from the list
    def remove(self, node):
        before = node.prev # save prev of the node given
        after = node.next # save after of node given 

        before.next = after # the node before is given a new after
        after.prev = before # and the node after is given a new before 


    # add a node at the newest end, just before right
    # we will call this later to add values 
    def insert(self, node):
        before = self.right.prev # get the node before right 
        before.next = node # sets that nodes next to the node given 

        node.prev = before # sets the new nodes prev to the one before it 
        node.next = self.right # makes the new nodes next right 

        self.right.prev = node # sets rights prev to the node given 


    def get(self, key: int) -> int:
        if key not in self.hashmap:
            return -1

        node = self.hashmap[key]
        self.remove(node)              # remove node
        self.insert(node)              # add same node back but gets put in the back
        return node.value



    def put(self, key: int, value: int) -> None:
        
        if key in self.hashmap:
            self.remove(self.hashmap[key])   # take out the old version

        node = Node(key, value) # create node 
        self.hashmap[key] = node # put in hashmap 
        self.insert(node) # insert node 

        if len(self.hashmap) > self.capacity: # if hashmap length is > capacity than
            oldest = self.left.next # grab oldest 
            self.remove(oldest) # remove 
            del self.hashmap[oldest.key]     # remove from hashmap 
        
