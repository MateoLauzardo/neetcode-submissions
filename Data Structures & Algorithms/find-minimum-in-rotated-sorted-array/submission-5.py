class Solution:
    def findMin(self, nums: List[int]) -> int:


        # GOAL -> find min value



        # binary search
        left = 0
        right = len(nums) - 1

        while left < right:

            middle = (left + right) // 2

            # we need to move right 
            if nums[middle] > nums[right]:
                left = middle + 1 

            else:
                right = middle 

        return nums[left]
        






        # # hard push approach
        # for i in range(len(nums) - 1):

        #     if nums[i] < nums[i+1]:
        #         continue 
        
        #     # we ran into a number that is smaller meaning 
        #     # that is our smallest value 
        #     else:
        #         return nums[i+1]
            

        # return nums[0]















     