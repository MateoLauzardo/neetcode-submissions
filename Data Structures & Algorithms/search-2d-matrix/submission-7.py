class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        for i in range(len(matrix)):
            for x in range(len(matrix[0])):

                if matrix[i][x] == target:
                    return True 

                
            
        return False 

        