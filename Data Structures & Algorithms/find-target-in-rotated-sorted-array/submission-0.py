class Solution:
    def search(self, nums: List[int], target: int) -> int:

        left = 0 
        right = len(nums) - 1

        while left <= right:

            middle = (left + right) // 2 

            # your solution
            if nums[middle] == target:
                return middle 



            if nums[left] <= nums[middle]:
                if nums[left] <= target < nums[middle]:
                    right = middle - 1
                else:
                    left = middle + 1 

            
            else:
                if nums[middle] < target <= nums[right]:
                    left = middle + 1       # target is in the sorted right half
                else:
                    right = middle - 1      # target must be in the left half

        return -1



