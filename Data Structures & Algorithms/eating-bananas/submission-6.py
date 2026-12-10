class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        

        left = 1
        right = max(piles)
        answer = right
        

        while left <= right:
            middle = (left + right) // 2 

            hours = 0 

            for bananas in piles:
                hours += (bananas + middle - 1) // middle  
            

            # try even lower, if it doesnt work we already 
            # saved answer 
            if hours <= h: 
                answer = middle
                right = middle - 1 

            # increase count 
            else:
                left = middle + 1

            
        return answer

            






        