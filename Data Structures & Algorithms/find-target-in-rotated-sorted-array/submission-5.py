class Solution:
    def search(self, nums: List[int], target: int) -> int:

        left = 0 
        right = len(nums) - 1

        while left <= right:
            
            # this is our index / aka answer variable 
            middle = (left + right) // 2 


            if nums[middle] == target:
                return middle 


            # this tells us not rotated fully 
            if nums[right] < nums[middle]:
                left = middle + 1 


            # rotated fully ( run it normally )
            else:
                right = middle - 1 


        return -1
        
