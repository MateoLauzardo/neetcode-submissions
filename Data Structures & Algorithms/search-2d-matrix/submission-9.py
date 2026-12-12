class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        for lists in matrix:
            for value in lists: 
                if value == target:
                    return True 

                
        return False     
        


        