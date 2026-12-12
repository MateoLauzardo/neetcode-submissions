class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        left = 1 
        right = max(piles)

        # place holder 
        answer = 0 


        while left <= right:
            
            middle = (left + right) // 2 

            total_hours = 0 

            for bananas in piles: 
                total_hours += math.ceil(bananas / middle)

            # we found a match, lets lower the amount to check 
            # again
            if total_hours <= h:
                answer = middle 
                right = middle - 1 


            else: 
                left = middle + 1 

                
        return answer 



            










        