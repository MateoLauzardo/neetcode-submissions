class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        left = 0 

        x = len(matrix)
        j = len(matrix[0])

        right = x * j - 1

        
        while left <= right:

            middle = (left + right) // 2 

            # apart of the same equation just two dif responses 
            row = middle // j # int
            col = middle % j # decimal

            if matrix[row][col] == target:
                return True 
                
            elif matrix[row][col] < target:
                left = middle + 1 

            else:
                right = middle - 1

            
        return False 