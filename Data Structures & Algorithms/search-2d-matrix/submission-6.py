class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        left = 0 

        x = len(matrix) #3
        j = len(matrix[0]) #4

        right = x * j - 1

        while left <= right:

            middle = (left + right) // 2 

            # to make row and col middle 
            row = middle // j 
            col = middle % j

            if matrix[row][col] == target:
                return True 

            elif matrix[row][col] < target:
                left = middle + 1

            else:
                right = middle - 1 

            
        return False 

        
        