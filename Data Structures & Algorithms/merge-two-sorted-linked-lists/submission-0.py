# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        # create a empty link list 
        new_list = ListNode(0)
        dummy = new_list


        while list1 and list2 is not None:

            if list1.val < list2.val: 
                # add list1 to dummy 
                dummy.next = list1 
                list1 = list1.next 

            else:
                # add list2 to dummy 
                dummy.next = list2 
                list2 = list2.next 

            # traverse  
            dummy = dummy.next 

        
        # than we need to count for if one list runs out b4 the other 
        if list1:
            dummy.next = list1 
            list1 = list1.next
            dummy = dummy.next 

        elif list2:
            dummy.next = list2 
            list2 = list2.next 
            dummy = dummy.next 

        
        # you want to skip the dummy 0 varaible we placed 
        return new_list.next


        