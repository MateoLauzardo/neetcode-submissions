# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next




# want to add the current value in list1 and value from list2 together 
# No, the two linked lists are not guaranteed to be the same length.
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:


        # # o (m + n)
        

        # # 1.) loop through both l1 and l2 -> Save values into arrays as ints l1 array and l2 array 
        # current = l1
        # l1_array = []
        # while current:
        #     l1_array.append(current.val)
        #     current = current.next 

        # current = l2
        # l2_array = []
        # while current:
        #     l2_array.append(current.val)
        #     current = current.next 




        new_list = ListNode(0)
        dummy = new_list
        carry = 0

        while l1 or l2 or carry:

            if l1:
                val1 = l1.val
            else:
                val1 = 0

            if l2:
                val2 = l2.val
            else:
                val2 = 0

            total = val1 + val2 + carry       # include carry from last round
            carry = total // 10               # save for next round

            dummy.next = ListNode(total % 10) # only one digit goes in the node
            dummy = dummy.next

            if l1:
                l1 = l1.next

            if l2:
                l2 = l2.next

        return new_list.next












        # # 2.)  than add them ontop of one another / identify which one is greater 
        # answer = [] 

        # range_of_looping = len(l1_array)


        # # if equal 
        # if len(l2_array) == len(l1_array):
        #     range_of_looping = len(l2_array)

        #     # makes sure we loop through longest 
        #     for i in range(0, len(l1_array)):
        #         answer.append(l1_array[i] + l2_array[i]) # this will give an errro 


        # # if length 2 is greater 
        # if len(l2_array) > len(l1_array):
        #     range_of_looping = len(l2_array)

        #     # makes sure we loop through longest 
        #     for i in range(0, len(l1_array)):
        #         answer.append(l1_array[i] + l2_array[i]) # this will give an errro 

        #     # adding the rest into the array using slicing 
        #     answer.append(l2_array[len(l2_array)::])


        # # if length 1 is greater 
        # else:
        #     range_of_looping = len(l1_array)

        #     # makes sure we loop through longest 
        #     for i in range(0, len(l2_array)):
        #         answer.append(l1_array[i] + l2_array[i]) # this will give an errro 

        #     # adding the rest into the array using slicing 
        #     answer.append(l1_array[len(l1_array)::])


        

