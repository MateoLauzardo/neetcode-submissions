class Solution:
    def findMin(self, nums: List[int]) -> int:


        # GOAL -> find min value



        for i in range(len(nums) - 1):

            if nums[i] < nums[i+1]:
                continue 
        
            # we ran into a number that is smaller meaning 
            # that is our smallest value 
            else:
                return nums[i+1]
            
            
        return nums[0]















        # # STEP 1.) -> finding how many turns        
        # counter = 1 

        # for i in range(len(nums) - 2):

        #     if nums[i] < nums[i+1]:
        #         counter += 1

        #     else: 
        #         break 
        

        # # STEP 2.) -> convert to ascending order
        # new_array = []


        # # if this is true, this means that your lowest value 
        # # if somewhere random
        # if counter < len(nums):
            
        #     first = nums[counter::]
        #     second = nums[0:counter-1] 

        #     new_array = first+second

        #     return new_array[0]



        # # rotates the exact length which products the og array
        # elif counter+1 == len(list):
        #     return nums[0]