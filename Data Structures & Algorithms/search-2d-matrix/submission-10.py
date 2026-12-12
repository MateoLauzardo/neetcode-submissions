class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        left = 0 

        C = len(matrix[0])
        R = len(matrix)

        right = (C * R) - 1
        
        
        # we do <= and -1 because we are looking for values within 
        # 1-40 not outside of it 
        while left <= right:

            middle = (left + right) // 2 

            # we need to grab our index and decimal 
            row = middle // C 
            col = middle % C

            if matrix[row][col] == target:
                return True 

            elif matrix[row][col] < target:
                left = middle + 1 

            else:
                right = middle - 1

            
        return False 