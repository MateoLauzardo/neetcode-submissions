# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:


        # this is a single link list NOT a double so we need to simulate. Not really as it only keeps track of the previous for the value we are currently on! 
        # if it was true double we would have the .prev for everything in memory 
        prev = None 
        current = head 

        while current is not None:
            next_node = current.next # save the next node 
            
            current.next = prev # change current.next into prev (reversing)

            prev = current # update prev 

            current = next_node 


        return prev 

            

