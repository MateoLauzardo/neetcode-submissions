class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        left = 0 
        r = len(matrix) # 3 
        c = len(matrix[0]) # 4
        right = (r * c) - 1  # 11 


        while left <= right:
            middle = (left + right) // 2

            row = middle // c  # 1 
            col = middle % c # 2 

            if matrix[row][col] == target:
                return True 

            elif matrix[row][col] < target:
                left = middle + 1 

            else:
                right = middle - 1 


            
        return False 