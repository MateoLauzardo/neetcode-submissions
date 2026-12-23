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


        hashmap = {}          # old node -> new node
        dummy = Node(0)
        tail = dummy

        # 1.) create each copy and connect next
        current = head
        while current:
            new_node = Node(current.val)
            hashmap[current] = new_node

            tail.next = new_node
            tail = tail.next
            current = current.next

        # 2.) connect random
        for key, value in hashmap.items():
            value.random = hashmap.get(key.random)

        return dummy.next





                