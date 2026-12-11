class Solution:
    def findMin(self, nums: List[int]) -> int:


        left = 0 
        right = len(nums) - 1

        while left < right:
            middle = (left + right) // 2

            lowest_value = nums[right]

            # if rotated, so lowest value near the left 
            if nums[right] < nums[middle]:
                lowest_value = min(lowest_value, nums[middle])
                left = middle + 1 


            # if fully rotated, just keep on shrinking 
            else:
                lowest_value = min(lowest_value, nums[middle])
                right = middle - 1 


        return lowest_value
