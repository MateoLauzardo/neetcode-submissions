class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        left = 0 

        m = len(matrix) # 3
        n = len(matrix[0]) # 4
        
        right = m * n - 1


        while left <= right:


            middle = (left + right) // 2

            row = middle // n
            col = middle % n


            if matrix[row][col] == target:
                return True 
            

            # shinrks in half 
            elif matrix[row][col] < target:
                left = middle + 1

            else:
                right = middle - 1

            

        return False 

        
        