"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""



# time complex is o(n)
# You make a deep copy: a list with the same values and the same connections, but built entirely from new nodes.
class Solution:
    
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':


        # 1.) iterate through current list / create new nodes / save next and random in hashmap 
        hashmap = {} 

        # create a copy of each node
        current = head

        
        while current:
            # random and next CAN be none, val is the only paramter required and thats all we gived 
            # create new node from val 
            # old 3   →   new 3   next=None  random=None
            # old 7   →   new 7   next=None  random=None
            # old 4   →   new 4   next=None  random=None
            # old 5   →   new 5   next=None  random=None
            hashmap[current] = Node(current.val)
            
            current = current.next

        
        # 2.) loop through hashmap / The goal is to connect the copies to each other.
        for key, value in hashmap.items():

            value.next = hashmap.get(key.next)
            value.random = hashmap.get(key.random)

        
        return hashmap.get(head) 





                