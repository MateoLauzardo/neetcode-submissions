# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:



        # 1.) get length of Linked list to solve space problem 

        count = 0
        current = head
        while current is not None:
            count += 1
            current = current.next
        

        # ----------------------------------------------------------------------------------------------


        # 2.) we are going to create a new list, add values from old list to new one. Have a base case which skips once we are on certain index 

        current = head  

        # edge case 
        if not current:
            return head

        counter = 0

        new_list = ListNode(0)
        dummy = new_list


        # new value from step 1 -> [1,2,3,4] -> 4 - n(2) = 2 index -> remove 3 
        updated_n = count - n 


        while current is not None:
            
            # if counter does equal "n" we want to skip 
            if counter == updated_n: 
                pass   

            # if coutner != "n" than add value and continue 
            else:
                dummy.next = current
                dummy = dummy.next 

            
            current = current.next
            counter += 1

        # we want to return head 
        dummy.next = None
        return new_list.next 









        