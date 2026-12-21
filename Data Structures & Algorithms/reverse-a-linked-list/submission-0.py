# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        # step 1.) 
        array = []
        current = head 

        while current is not None:
            array.append(current.val)
            current = current.next 

        array = array[::-1]


        # step 2.)
        dummy = ListNode(0)
        current = dummy

        for val in array:
            current.next = ListNode(val)   # make a node and attach it
            current = current.next         # move forward

        return dummy.next                  # skip the dummy, return the real head

