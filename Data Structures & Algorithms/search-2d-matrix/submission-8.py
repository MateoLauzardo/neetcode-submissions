class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        left = 0 
        c = len(matrix)
        r = len(matrix[0]) # 
        right = r * c - 1 


        while left <= right:

            middle = (left + right) // 2 

            col = middle // r 
            row = middle % r 

            if matrix[col][row] == target:
                return True 

            # move to the right 
            elif matrix[col][row] < target:
                left = middle + 1 

            # move the the left 
            else:
                right = middle - 1
            

        return False 

            





        