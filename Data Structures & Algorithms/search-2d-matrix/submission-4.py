class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        # [1,2,4,8]
        for x in range(len(matrix)):
            for y in range(len(matrix[0])):
                if matrix[x][y] == target:
                    return True 

               
        return False 
        