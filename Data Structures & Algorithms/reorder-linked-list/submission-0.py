# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:


        # 0.) base case
        # must have 3 nodes
        if not head or not head.next or not head.next.next:
            return


        # -------------------------------------------


        # 1.) find middle of link list (4:44)
        slow = head 
        fast = head 

        while fast and fast.next:
            slow = slow.next # this will be your middle value 
            fast = fast.next.next 


        # -------------------------------------------

        # 2.) reverse second half 

        curr = slow.next # this varaible is the first element of second list
        slow.next = None # we cut them off 
        
        prev = None 
        current = curr 
        
        # this reverses the second half 
        while current is not None:
            # save next value 
            next_value = current.next 

            # reverse
            current.next = prev 

            # update prev
            prev = current 

            # update current 
            current = next_value 


        back = prev # front of the right list 
        front = head # front of the left list 



        # -------------------------------------------

        # 3.) interleaving 

        while back:
            front_temp = front.next 
            back_temp = back.next 

            front.next = back 
            back.next = front_temp 

            front = front_temp 
            back = back_temp 

        return


