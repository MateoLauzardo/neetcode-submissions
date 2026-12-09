class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        # [1,2,4,8]
        list_inside = matrix[0]

        for x in range(len(matrix)):
            for y in range(len(list_inside)):
                if matrix[x][y] == target:
                    return True 

               
        return False 
        