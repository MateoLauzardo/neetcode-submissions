class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        left_array = [0] * len(nums) # [0, 0, 0, 0]
        left_array[0] = 1

        right_array = [0] * len(nums) # [0, 0, 0, 0]
        right_array[-1] = 1


        # filling out left_array
        for i in range(1, len(nums)):
            left_array[i] = left_array[i - 1] * nums[i - 1]
            
        for i in range(len(nums) -2, -1, -1):
            right_array[i] = right_array[i+1] * nums[i+1]
            

        answer = []

        for i in range(len(nums)):
            total = left_array[i] * right_array[i]
            answer.append(total)

        
        return answer 