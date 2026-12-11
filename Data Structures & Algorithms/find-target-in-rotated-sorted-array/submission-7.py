class Solution:
    def search(self, nums: List[int], target: int) -> int:

        left = 0 
        right = len(nums) - 1

        while left <= right:
            
            # this is our index / aka answer variable 
            middle = (left + right) // 2 


            if nums[middle] == target:
                return middle 


            # one ascending run, no drop
            # okay so left is organized ( just do it normally )
            if nums[left] <= nums[middle]:
                # hey our anser is in between these two
                if nums[left] <= target < nums[middle]:
                    right = middle - 1

                # the target is not in left half, even though its a
                # full run so we move to the right 
                else:
                    left = middle + 1 
                    

            # left is disorganized
            else:
                # in between these 2 
                if nums[middle] < target <= nums[right]:
                    left = middle + 1 
                else:
                    right = middle - 1

                    
                    


        return -1
        
