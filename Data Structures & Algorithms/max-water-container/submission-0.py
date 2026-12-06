class Solution:
    def maxArea(self, heights: List[int]) -> int:

        # width = pointer2 - pointer1 
        # height = min(pointer1, pointer2)

        left = 0 
        right = len(heights) - 1 
        max_store = 0 

        while left < right: 
            

            # represents our width (5)
            width = right -left

            # get our height (1)
            height = min(heights[left], heights[right])

            # calculate the max_store
            max_store = max(max_store, width * height)

            # section that moves the pointers 
            if heights[left] < heights[right]:
                left += 1

            else:
                right -= 1 
            

        return max_store 